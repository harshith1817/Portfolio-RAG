class ContextFormatter:

    def format(self, contexts):

        formatted = []

        for context in contexts:

            tool = context["tool"].upper()

            formatted.append(f"\n========== {tool} ==========\n")

            result = context["result"]

            if isinstance(result, dict):

                for key, value in result.items():

                    formatted.append(f"{key}:\n{value}\n")

            else:

                formatted.append(f"{result}\n")

        return "\n".join(formatted)
    
# class ContextFormatter:

#     def format(self, contexts):

#         sections = []

#         for context in contexts:

#             tool = context["tool"]

#             result = context["result"]

#             if tool == "github":
#                 sections.append(
#                     self._format_github(result)
#                 )

#             elif tool == "resume":
#                 sections.append(
#                     self._format_resume(result)
#                 )

#             elif tool == "portfolio":
#                 sections.append(
#                     self._format_portfolio(result)
#                 )

#         return "\n\n".join(sections)