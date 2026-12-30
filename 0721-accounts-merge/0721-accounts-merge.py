from collections import defaultdict

class Solution(object):
    def accountsMerge(self, accounts):

        graph = defaultdict(list)
        email_to_name = {}

        
        for account in accounts:
            name = account[0]

            first_email = account[1]

            for email in account[1:]:
                graph[first_email].append(email)
                graph[email].append(first_email)

                email_to_name[email] = name

        visited = set()
        result = []

        def dfs(email, emails):
            visited.add(email)
            emails.append(email)

            for neighbor in graph[email]:
                if neighbor not in visited:
                    dfs(neighbor, emails)

        for email in graph:

            if email not in visited:

                emails = []

                dfs(email, emails)

                emails.sort()

                name = email_to_name[email]

                result.append([name] + emails)

        return result