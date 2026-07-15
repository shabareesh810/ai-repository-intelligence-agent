from pathlib import Path


class ContextAgent:

    def __init__(self, max_context_size=120000):
        self.max_context_size = max_context_size

    def build_context(self, selected_files):

        context = []

        current_size = 0

        for file in selected_files:

            try:

                with open(file["path"], "r", encoding="utf-8") as f:
                    code = f.read()

                file_context = f"""
============================================================
FILE NAME : {file["name"]}
FILE PATH : {file["path"]}
FILE SIZE : {file["size"]} bytes
============================================================

{code}

"""

                if current_size + len(file_context) > self.max_context_size:
                    print(
                        f"⚠️ Context limit reached. Skipping remaining files."
                    )
                    break

                context.append(file_context)

                current_size += len(file_context)

            except UnicodeDecodeError:
                print(f"⚠️ Skipping binary file: {file['name']}")

            except Exception as e:
                print(f"❌ Failed reading {file['name']}")
                print(e)

        print(f"\n✅ Repository Context Size : {current_size} characters")

        return "\n".join(context)