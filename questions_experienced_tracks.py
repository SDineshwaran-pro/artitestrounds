"""
questions_experienced_tracks.py — Curated technical question banks for
experienced-level tracks beyond Data Engineer (which lives in
questions_dataeng.py). Each track: 6-9 hand-written questions covering
core concepts, with ideal_answer + keywords for the local TF-IDF/rubric
scorer in scorer.py.
"""

TRACKS = {}

TRACKS["Web Developer"] = [
    {
        "id": "web_01", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "What is the difference between localStorage, sessionStorage, and cookies?",
        "ideal_answer": "localStorage persists data with no expiration until cleared, sessionStorage persists only for the tab's session, and cookies are small pieces of data sent with every HTTP request and can have expiration dates, making them useful for server-side session tracking.",
        "keywords": ["localstorage", "sessionstorage", "cookie", "expiration", "http request"], "min_words": 20,
    },
    {
        "id": "web_02", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "Explain the CSS box model.",
        "ideal_answer": "The box model describes how an element's size is calculated from content, padding, border, and margin. Content is the innermost area, padding adds space inside the border, the border wraps padding and content, and margin adds space outside the border between elements.",
        "keywords": ["content", "padding", "border", "margin", "box model"], "min_words": 20,
    },
    {
        "id": "web_03", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "What is responsive web design and how do you implement it?",
        "ideal_answer": "Responsive design makes a site adapt to different screen sizes using flexible grids, relative units, and CSS media queries to apply different styles at different breakpoints, ensuring usability across mobile, tablet, and desktop.",
        "keywords": ["responsive", "media query", "breakpoint", "flexible", "mobile"], "min_words": 20,
    },
    {
        "id": "web_04", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "What is the difference between REST and GraphQL APIs?",
        "ideal_answer": "REST exposes multiple fixed endpoints returning fixed data shapes, often leading to over- or under-fetching, while GraphQL exposes a single endpoint where clients specify exactly the fields they need in one query, reducing over-fetching but adding complexity on the server.",
        "keywords": ["rest", "graphql", "endpoint", "over-fetching", "query"], "min_words": 20,
    },
    {
        "id": "web_05", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "How do you optimize a website's page load performance?",
        "ideal_answer": "I would minify and bundle CSS/JS, compress and lazy-load images, use a CDN, enable caching headers, reduce render-blocking resources, and audit performance using tools like Lighthouse.",
        "keywords": ["minify", "lazy load", "cdn", "cache", "lighthouse", "compress"], "min_words": 20,
    },
    {
        "id": "web_06", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "What is Cross-Site Scripting (XSS) and how do you prevent it?",
        "ideal_answer": "XSS is an attack where malicious scripts are injected into pages viewed by other users. Prevention includes escaping/encoding user input before rendering, using a Content-Security-Policy, and avoiding directly injecting untrusted HTML into the DOM.",
        "keywords": ["xss", "injection", "escape", "csp", "sanitize"], "min_words": 20,
    },
    {
        "id": "web_07", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "Explain the difference between synchronous and asynchronous JavaScript execution.",
        "ideal_answer": "Synchronous code executes line by line, blocking further execution until the current operation finishes, while asynchronous code, using callbacks, promises, or async/await, lets long-running operations like network requests run in the background without blocking the main thread.",
        "keywords": ["synchronous", "asynchronous", "callback", "promise", "async/await", "block"], "min_words": 20,
    },
    {
        "id": "web_08", "category": "Web Developer", "track": "Web Developer", "level": "Experienced", "type": "technical",
        "question": "What are web accessibility (a11y) best practices you follow?",
        "ideal_answer": "I use semantic HTML, provide alt text for images, ensure sufficient color contrast, make interactive elements keyboard-navigable, and use ARIA attributes where semantic HTML isn't enough.",
        "keywords": ["accessibility", "semantic html", "alt text", "aria", "keyboard", "contrast"], "min_words": 20,
    },
]

TRACKS["SQL Developer"] = [
    {
        "id": "sqldev_01", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "What is a stored procedure and when would you use one?",
        "ideal_answer": "A stored procedure is a precompiled set of SQL statements stored in the database and executed as a unit. I'd use one to encapsulate complex business logic, improve performance by reducing network round trips, and centralize logic reused across applications.",
        "keywords": ["stored procedure", "precompiled", "business logic", "performance"], "min_words": 20,
    },
    {
        "id": "sqldev_02", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "Explain ACID properties in the context of database transactions.",
        "ideal_answer": "ACID stands for Atomicity, meaning a transaction fully completes or fully rolls back; Consistency, meaning the database moves between valid states; Isolation, meaning concurrent transactions don't interfere with each other; and Durability, meaning committed changes survive crashes.",
        "keywords": ["atomicity", "consistency", "isolation", "durability", "transaction"], "min_words": 25,
    },
    {
        "id": "sqldev_03", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "What is normalization, and when might you intentionally denormalize a schema?",
        "ideal_answer": "Normalization organizes data to reduce redundancy by splitting it into related tables following normal forms. I might denormalize intentionally for read-heavy reporting workloads or data warehouses where query performance matters more than avoiding redundancy.",
        "keywords": ["normalization", "redundancy", "denormalize", "normal form", "performance"], "min_words": 20,
    },
    {
        "id": "sqldev_04", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "How would you diagnose and fix a slow-running SQL query?",
        "ideal_answer": "I would check the execution plan to find full table scans or missing indexes, add appropriate indexes, rewrite subqueries as joins where beneficial, avoid SELECT *, and check for outdated statistics or table bloat.",
        "keywords": ["execution plan", "index", "full table scan", "subquery", "statistics"], "min_words": 20,
    },
    {
        "id": "sqldev_05", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "What is the difference between a CTE and a subquery?",
        "ideal_answer": "A Common Table Expression, defined with WITH, is a named temporary result set that improves readability and can be referenced multiple times or recursively, while a subquery is an inline nested query usually used once within a larger statement.",
        "keywords": ["cte", "with clause", "subquery", "recursive", "readability"], "min_words": 20,
    },
    {
        "id": "sqldev_06", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "Explain database transaction isolation levels and a scenario for choosing one.",
        "ideal_answer": "Isolation levels like Read Uncommitted, Read Committed, Repeatable Read, and Serializable control how much transactions can see of each other's uncommitted changes. I'd choose a stricter level like Serializable for financial transactions where consistency matters more than concurrency.",
        "keywords": ["isolation level", "read committed", "serializable", "concurrency", "dirty read"], "min_words": 20,
    },
    {
        "id": "sqldev_07", "category": "SQL Developer", "track": "SQL Developer", "level": "Experienced", "type": "technical",
        "question": "How do window functions differ from GROUP BY aggregations?",
        "ideal_answer": "GROUP BY collapses rows into one row per group, while window functions like SUM() OVER() or ROW_NUMBER() OVER() compute aggregates or rankings across a partition while still returning one row per original record.",
        "keywords": ["window function", "group by", "partition by", "row_number", "aggregate"], "min_words": 20,
    },
]

TRACKS["Full Stack Developer"] = [
    {
        "id": "fs_01", "category": "Full Stack Developer", "track": "Full Stack Developer", "level": "Experienced", "type": "technical",
        "question": "How do you design the communication between frontend and backend in a full stack application?",
        "ideal_answer": "I would design a clear REST or GraphQL API contract, define request/response schemas, handle authentication with tokens like JWT, and use consistent error handling and status codes so the frontend can react predictably.",
        "keywords": ["api contract", "rest", "jwt", "authentication", "error handling"], "min_words": 20,
    },
    {
        "id": "fs_02", "category": "Full Stack Developer", "track": "Full Stack Developer", "level": "Experienced", "type": "technical",
        "question": "Explain how you would implement authentication and authorization in a web application.",
        "ideal_answer": "Authentication verifies who a user is, typically via credentials leading to a session or JWT token, while authorization determines what that authenticated user can access, often through roles or permissions checked on protected routes.",
        "keywords": ["authentication", "authorization", "jwt", "session", "role"], "min_words": 20,
    },
    {
        "id": "fs_03", "category": "Full Stack Developer", "track": "Full Stack Developer", "level": "Experienced", "type": "technical",
        "question": "What is the difference between server-side rendering (SSR) and client-side rendering (CSR)?",
        "ideal_answer": "SSR renders HTML on the server and sends a fully-formed page to the browser, improving initial load time and SEO, while CSR sends a minimal HTML shell and lets JavaScript render content in the browser, which can be faster after the first load but slower initially.",
        "keywords": ["ssr", "csr", "seo", "initial load", "javascript"], "min_words": 20,
    },
    {
        "id": "fs_04", "category": "Full Stack Developer", "track": "Full Stack Developer", "level": "Experienced", "type": "technical",
        "question": "How would you structure a scalable folder/module architecture for a full stack project?",
        "ideal_answer": "I would separate concerns into layers such as routes/controllers, services for business logic, models for data access, and shared utilities, keeping frontend and backend in clearly separated directories or repositories with consistent naming conventions.",
        "keywords": ["controller", "service", "model", "separation of concerns", "architecture"], "min_words": 20,
    },
    {
        "id": "fs_05", "category": "Full Stack Developer", "track": "Full Stack Developer", "level": "Experienced", "type": "technical",
        "question": "How do you handle state management across a large frontend application?",
        "ideal_answer": "I would use a centralized state management approach like Redux, Zustand, or React Context for shared global state, keeping local component state for UI-only concerns, and normalize data shape to avoid duplication.",
        "keywords": ["state management", "redux", "context", "global state", "normalize"], "min_words": 20,
    },
    {
        "id": "fs_06", "category": "Full Stack Developer", "track": "Full Stack Developer", "level": "Experienced", "type": "technical",
        "question": "What strategies do you use for handling errors consistently across frontend and backend?",
        "ideal_answer": "On the backend I'd use centralized error-handling middleware returning consistent status codes and error shapes, and on the frontend I'd catch these responses centrally, show user-friendly messages, and log unexpected errors for monitoring.",
        "keywords": ["error handling", "middleware", "status code", "logging", "monitoring"], "min_words": 20,
    },
]

TRACKS["Networking"] = [
    {
        "id": "net_01", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "Explain the OSI model and what each layer is responsible for.",
        "ideal_answer": "The OSI model has seven layers: Physical for raw bit transmission, Data Link for framing and MAC addressing, Network for routing and IP addressing, Transport for reliable delivery via TCP/UDP, Session for managing connections, Presentation for data formatting/encryption, and Application for end-user protocols like HTTP.",
        "keywords": ["osi model", "physical", "data link", "network layer", "transport", "application layer"], "min_words": 25,
    },
    {
        "id": "net_02", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "What is the difference between TCP and UDP?",
        "ideal_answer": "TCP is connection-oriented and guarantees ordered, reliable delivery through acknowledgments and retransmission, making it suited for things like web pages and file transfer, while UDP is connectionless with no delivery guarantee but lower overhead, suited for streaming or gaming.",
        "keywords": ["tcp", "udp", "connection-oriented", "reliable", "connectionless"], "min_words": 20,
    },
    {
        "id": "net_03", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "How does DNS resolution work when you type a URL into a browser?",
        "ideal_answer": "The browser checks its cache, then the OS resolver queries a recursive DNS server, which queries root, TLD, and authoritative name servers if not cached, eventually returning the IP address so the browser can establish a connection to the server.",
        "keywords": ["dns", "recursive", "authoritative", "cache", "ip address"], "min_words": 20,
    },
    {
        "id": "net_04", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "What is subnetting and why is it used?",
        "ideal_answer": "Subnetting divides a larger network into smaller logical sub-networks using a subnet mask, which improves security, reduces broadcast traffic, and allows more efficient allocation of IP address space.",
        "keywords": ["subnet", "subnet mask", "ip address", "broadcast", "network"], "min_words": 15,
    },
    {
        "id": "net_05", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "Explain the three-way handshake in TCP.",
        "ideal_answer": "The client sends a SYN packet to initiate a connection, the server responds with a SYN-ACK acknowledging it, and the client replies with an ACK, at which point the connection is established and data transfer can begin.",
        "keywords": ["syn", "ack", "syn-ack", "handshake", "tcp connection"], "min_words": 15,
    },
    {
        "id": "net_06", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "What is a firewall and what role does it play in network security?",
        "ideal_answer": "A firewall monitors and filters incoming and outgoing network traffic based on defined security rules, blocking unauthorized access while allowing legitimate traffic, and can operate at the packet, stateful, or application layer.",
        "keywords": ["firewall", "traffic", "security rule", "filter", "packet"], "min_words": 15,
    },
    {
        "id": "net_07", "category": "Networking", "track": "Networking", "level": "Experienced", "type": "technical",
        "question": "How would you troubleshoot a 'cannot connect to the internet' issue on a workstation?",
        "ideal_answer": "I would check physical/Wi-Fi connectivity, verify IP configuration with ipconfig or ifconfig, test DNS resolution and gateway reachability with ping, check for proxy or firewall misconfiguration, and isolate whether the issue is local or network-wide.",
        "keywords": ["ipconfig", "ping", "dns", "gateway", "troubleshoot"], "min_words": 20,
    },
]

TRACKS["Support Roles"] = [
    {
        "id": "sup_01", "category": "Support Roles", "track": "Support Roles", "level": "Experienced", "type": "technical",
        "question": "How do you handle an angry or frustrated customer on a support call?",
        "ideal_answer": "I would stay calm, actively listen without interrupting, acknowledge their frustration, avoid getting defensive, and focus on clearly explaining the next steps to resolve their issue, escalating if needed.",
        "keywords": ["listen", "calm", "acknowledge", "escalate", "resolve"], "min_words": 20,
    },
    {
        "id": "sup_02", "category": "Support Roles", "track": "Support Roles", "level": "Experienced", "type": "technical",
        "question": "Walk me through how you would troubleshoot a ticket where a user says 'the application is slow.'",
        "ideal_answer": "I would gather specifics like when it started, what actions trigger it, check recent changes or deployments, review logs and resource usage, reproduce the issue if possible, and narrow down whether it's client-side, network, or server-side before escalating.",
        "keywords": ["reproduce", "logs", "troubleshoot", "root cause", "escalate"], "min_words": 25,
    },
    {
        "id": "sup_03", "category": "Support Roles", "track": "Support Roles", "level": "Experienced", "type": "technical",
        "question": "How do you prioritize multiple support tickets at once?",
        "ideal_answer": "I would prioritize based on severity and business impact, such as an outage affecting many users over a minor cosmetic bug, following SLA commitments, and communicating expected timelines to affected users.",
        "keywords": ["priority", "severity", "sla", "impact", "communicate"], "min_words": 20,
    },
    {
        "id": "sup_04", "category": "Support Roles", "track": "Support Roles", "level": "Experienced", "type": "technical",
        "question": "What is a ticketing/ITSM system and why is documentation important in support work?",
        "ideal_answer": "A ticketing system like Zendesk or ServiceNow tracks, categorizes, and manages support requests through their lifecycle. Documentation matters because it creates a knowledge base for recurring issues, speeds up resolution, and provides an audit trail for accountability.",
        "keywords": ["ticketing system", "documentation", "knowledge base", "audit trail"], "min_words": 20,
    },
    {
        "id": "sup_05", "category": "Support Roles", "track": "Support Roles", "level": "Experienced", "type": "technical",
        "question": "Describe a time you had to explain a technical issue to a non-technical person.",
        "ideal_answer": "I would translate the technical cause into a simple analogy or plain-language explanation, avoid jargon, focus on what it means for them practically, and check that they understood before moving on.",
        "keywords": ["explain", "non-technical", "analogy", "plain language", "clarify"], "min_words": 20,
    },
    {
        "id": "sup_06", "category": "Support Roles", "track": "Support Roles", "level": "Experienced", "type": "technical",
        "question": "What steps would you take if you don't know the answer to a customer's question?",
        "ideal_answer": "I would be honest that I need to check, avoid guessing, consult documentation or a senior colleague, and follow up with the customer promptly rather than leaving them without a response.",
        "keywords": ["honest", "escalate", "follow up", "documentation", "colleague"], "min_words": 15,
    },
]

TRACKS["CRM Developer"] = [
    {
        "id": "crm_01", "category": "CRM Developer", "track": "CRM Developer", "level": "Experienced", "type": "technical",
        "question": "What is the difference between a workflow rule and a trigger in a CRM platform like Salesforce?",
        "ideal_answer": "A workflow rule is a declarative, point-and-click automation for simple field updates or email alerts based on record criteria, while a trigger is custom code (e.g. Apex) that runs before or after database operations, allowing complex logic that declarative tools can't handle.",
        "keywords": ["workflow rule", "trigger", "apex", "declarative", "automation"], "min_words": 20,
    },
    {
        "id": "crm_02", "category": "CRM Developer", "track": "CRM Developer", "level": "Experienced", "type": "technical",
        "question": "How would you design a custom object and its relationships in a CRM system?",
        "ideal_answer": "I would define fields specific to the business need, choose the right relationship type such as lookup for loose association or master-detail for ownership and cascading deletes, and ensure sharing/security rules align with the org's access model.",
        "keywords": ["custom object", "lookup relationship", "master-detail", "sharing rule", "field"], "min_words": 20,
    },
    {
        "id": "crm_03", "category": "CRM Developer", "track": "CRM Developer", "level": "Experienced", "type": "technical",
        "question": "How do you handle bulk data operations without hitting governor limits (e.g. in Salesforce Apex)?",
        "ideal_answer": "I would avoid SOQL queries or DML statements inside loops, use bulk-safe patterns processing collections of records at once, and leverage batch or queueable Apex for very large data volumes.",
        "keywords": ["governor limit", "bulk", "soql", "dml", "batch apex"], "min_words": 20,
    },
    {
        "id": "crm_04", "category": "CRM Developer", "track": "CRM Developer", "level": "Experienced", "type": "technical",
        "question": "What is the difference between a CRM's sandbox and production environment, and why does it matter?",
        "ideal_answer": "A sandbox is an isolated copy of the environment used for development and testing without affecting real customer data, while production holds live business data. Changes are built and tested in a sandbox and deployed to production through a controlled release process.",
        "keywords": ["sandbox", "production", "deployment", "testing", "isolated"], "min_words": 20,
    },
    {
        "id": "crm_05", "category": "CRM Developer", "track": "CRM Developer", "level": "Experienced", "type": "technical",
        "question": "How would you integrate a CRM system with an external application or API?",
        "ideal_answer": "I would use the CRM's REST or SOAP API, authenticate securely with OAuth, map data fields between systems, handle rate limits and errors gracefully, and consider middleware or an integration platform for complex multi-system syncs.",
        "keywords": ["rest api", "oauth", "integration", "middleware", "rate limit"], "min_words": 20,
    },
    {
        "id": "crm_06", "category": "CRM Developer", "track": "CRM Developer", "level": "Experienced", "type": "technical",
        "question": "How do you approach data quality and deduplication in a CRM?",
        "ideal_answer": "I would set up matching rules to detect duplicate records based on key fields, use validation rules to enforce required data formats, and periodically run deduplication and cleansing jobs to maintain trustworthy data.",
        "keywords": ["deduplication", "matching rule", "validation rule", "data quality"], "min_words": 20,
    },
]

TRACKS["Angular"] = [
    {
        "id": "ng_01", "category": "Angular", "track": "Angular", "level": "Experienced", "type": "technical",
        "question": "What is the difference between a component and a service in Angular?",
        "ideal_answer": "A component controls a view with its own template and logic, while a service holds reusable business logic or data-fetching code that can be injected into multiple components via Angular's dependency injection system.",
        "keywords": ["component", "service", "dependency injection", "template", "reusable"], "min_words": 20,
    },
    {
        "id": "ng_02", "category": "Angular", "track": "Angular", "level": "Experienced", "type": "technical",
        "question": "Explain Angular's change detection mechanism.",
        "ideal_answer": "Angular's change detection checks the component tree for changes to data bindings and updates the DOM accordingly, traditionally using Zone.js to detect async events, with strategies like OnPush allowing components to skip checks unless their inputs change, improving performance.",
        "keywords": ["change detection", "zone.js", "onpush", "data binding", "performance"], "min_words": 20,
    },
    {
        "id": "ng_03", "category": "Angular", "track": "Angular", "level": "Experienced", "type": "technical",
        "question": "What are Observables and how are they used with RxJS in Angular?",
        "ideal_answer": "Observables represent streams of asynchronous data over time. RxJS provides operators like map, filter, and switchMap to transform and combine these streams, commonly used for HTTP requests, form value changes, and event handling in Angular.",
        "keywords": ["observable", "rxjs", "operator", "asynchronous", "stream"], "min_words": 20,
    },
    {
        "id": "ng_04", "category": "Angular", "track": "Angular", "level": "Experienced", "type": "technical",
        "question": "What is the purpose of Angular modules (NgModules)?",
        "ideal_answer": "NgModules group related components, directives, pipes, and services together, declaring what belongs to the module and what it imports/exports, which helps organize the application and enables lazy loading of feature modules.",
        "keywords": ["ngmodule", "declare", "import", "export", "lazy loading"], "min_words": 15,
    },
    {
        "id": "ng_05", "category": "Angular", "track": "Angular", "level": "Experienced", "type": "technical",
        "question": "How does dependency injection work in Angular?",
        "ideal_answer": "Angular's injector maintains a registry of providers and creates or reuses instances of services, injecting them into constructors of components or other services that declare them as dependencies, promoting loose coupling and testability.",
        "keywords": ["dependency injection", "injector", "provider", "constructor", "loose coupling"], "min_words": 20,
    },
    {
        "id": "ng_06", "category": "Angular", "track": "Angular", "level": "Experienced", "type": "technical",
        "question": "How would you optimize the performance of a large Angular application?",
        "ideal_answer": "I would use OnPush change detection, lazy-load feature modules, use trackBy in *ngFor loops, avoid heavy computation in templates, and use pure pipes instead of function calls in bindings.",
        "keywords": ["onpush", "lazy load", "trackby", "pure pipe", "performance"], "min_words": 20,
    },
]

TRACKS["Node"] = [
    {
        "id": "node_01", "category": "Node", "track": "Node", "level": "Experienced", "type": "technical",
        "question": "Explain the Node.js event loop and how it enables non-blocking I/O.",
        "ideal_answer": "Node.js runs on a single thread but delegates I/O operations to the system/libuv thread pool, using an event loop that processes callbacks, promises, and timers in phases once the current call stack is clear, allowing it to handle many concurrent operations without blocking.",
        "keywords": ["event loop", "non-blocking", "callback", "libuv", "single thread"], "min_words": 20,
    },
    {
        "id": "node_02", "category": "Node", "track": "Node", "level": "Experienced", "type": "technical",
        "question": "What is middleware in Express.js and how does it work?",
        "ideal_answer": "Middleware are functions that have access to the request, response, and next function, executed in sequence for each incoming request. They can modify the request/response, end the cycle, or call next() to pass control to the next middleware, used for things like logging, authentication, and error handling.",
        "keywords": ["middleware", "express", "request", "response", "next()"], "min_words": 20,
    },
    {
        "id": "node_03", "category": "Node", "track": "Node", "level": "Experienced", "type": "technical",
        "question": "How do you handle unhandled promise rejections and errors in a Node.js application?",
        "ideal_answer": "I would use try/catch with async/await, attach .catch() to promises, set up a global 'unhandledRejection' listener as a safety net, and use centralized error-handling middleware in Express to return consistent error responses.",
        "keywords": ["try/catch", "async/await", "unhandledrejection", "error handling middleware"], "min_words": 20,
    },
    {
        "id": "node_04", "category": "Node", "track": "Node", "level": "Experienced", "type": "technical",
        "question": "What is the difference between process.nextTick(), setImmediate(), and setTimeout() in Node.js?",
        "ideal_answer": "process.nextTick() queues a callback to run before the event loop continues to the next phase, setImmediate() runs after I/O events in the check phase, and setTimeout() schedules a callback after at least the specified delay, with nextTick generally running earliest.",
        "keywords": ["nexttick", "setimmediate", "settimeout", "event loop phase"], "min_words": 20,
    },
    {
        "id": "node_05", "category": "Node", "track": "Node", "level": "Experienced", "type": "technical",
        "question": "How would you scale a Node.js application to handle more traffic?",
        "ideal_answer": "I would use the cluster module or a process manager like PM2 to run multiple instances across CPU cores, put a load balancer in front, cache frequent responses, and offload CPU-heavy tasks to worker threads or separate services.",
        "keywords": ["cluster", "pm2", "load balancer", "worker thread", "scale"], "min_words": 20,
    },
    {
        "id": "node_06", "category": "Node", "track": "Node", "level": "Experienced", "type": "technical",
        "question": "What are streams in Node.js and when would you use them?",
        "ideal_answer": "Streams process data in chunks rather than loading it all into memory at once, useful for reading large files, handling file uploads, or piping data between sources and destinations efficiently, reducing memory usage.",
        "keywords": ["stream", "chunk", "memory", "pipe", "readable", "writable"], "min_words": 15,
    },
]

TRACKS["Next.js"] = [
    {
        "id": "next_01", "category": "Next.js", "track": "Next.js", "level": "Experienced", "type": "technical",
        "question": "What is the difference between getStaticProps, getServerSideProps, and client-side fetching in Next.js?",
        "ideal_answer": "getStaticProps fetches data at build time for static generation, getServerSideProps fetches data on every request on the server for always-fresh content, and client-side fetching happens in the browser after the page loads, useful for user-specific or frequently changing data.",
        "keywords": ["getstaticprops", "getserversideprops", "build time", "client-side fetching"], "min_words": 20,
    },
    {
        "id": "next_02", "category": "Next.js", "track": "Next.js", "level": "Experienced", "type": "technical",
        "question": "Explain file-based routing in Next.js.",
        "ideal_answer": "Next.js automatically creates routes based on the file structure inside the pages or app directory, where a file like pages/about.js becomes the /about route, and dynamic routes are created using bracket syntax like [id].js.",
        "keywords": ["file-based routing", "pages directory", "dynamic route", "bracket syntax"], "min_words": 15,
    },
    {
        "id": "next_03", "category": "Next.js", "track": "Next.js", "level": "Experienced", "type": "technical",
        "question": "What is Incremental Static Regeneration (ISR) in Next.js?",
        "ideal_answer": "ISR allows statically generated pages to be updated after build time by regenerating them in the background at a specified revalidation interval, combining the performance of static pages with the freshness of dynamic data.",
        "keywords": ["isr", "revalidate", "static generation", "background regeneration"], "min_words": 15,
    },
    {
        "id": "next_04", "category": "Next.js", "track": "Next.js", "level": "Experienced", "type": "technical",
        "question": "How do API routes work in Next.js?",
        "ideal_answer": "API routes let you build backend endpoints inside the same Next.js project under the pages/api or app/api directory, each file exporting a handler function that runs server-side, useful for form submissions or proxying external APIs.",
        "keywords": ["api route", "server-side", "handler", "pages/api", "backend"], "min_words": 15,
    },
    {
        "id": "next_05", "category": "Next.js", "track": "Next.js", "level": "Experienced", "type": "technical",
        "question": "How would you optimize images and fonts in a Next.js application?",
        "ideal_answer": "I would use the built-in Image component for automatic resizing, lazy loading, and format optimization, and use next/font to self-host and optimize font loading, avoiding layout shift and reducing external requests.",
        "keywords": ["image optimization", "next/font", "lazy loading", "layout shift"], "min_words": 15,
    },
]

TRACKS["JavaScript"] = [
    {
        "id": "js_01", "category": "JavaScript", "track": "JavaScript", "level": "Experienced", "type": "technical",
        "question": "Explain closures in JavaScript with an example use case.",
        "ideal_answer": "A closure is a function that retains access to variables from its outer lexical scope even after the outer function has returned. This is commonly used for creating private variables, such as a counter function that keeps its count private between calls.",
        "keywords": ["closure", "lexical scope", "private variable", "outer function"], "min_words": 20,
    },
    {
        "id": "js_02", "category": "JavaScript", "track": "JavaScript", "level": "Experienced", "type": "technical",
        "question": "What is the difference between '==' and '===' in JavaScript?",
        "ideal_answer": "'==' compares values after performing type coercion, so '5' == 5 is true, while '===' compares both value and type without coercion, so '5' === 5 is false. Strict equality is generally preferred to avoid unexpected coercion bugs.",
        "keywords": ["type coercion", "strict equality", "loose equality", "==", "==="], "min_words": 15,
    },
    {
        "id": "js_03", "category": "JavaScript", "track": "JavaScript", "level": "Experienced", "type": "technical",
        "question": "Explain how prototypal inheritance works in JavaScript.",
        "ideal_answer": "Every JavaScript object has an internal link to a prototype object, and when a property isn't found on the object itself, the engine looks up the prototype chain until it finds it or reaches null, allowing objects to share behavior without classical class-based inheritance.",
        "keywords": ["prototype", "prototype chain", "inheritance", "object"], "min_words": 20,
    },
    {
        "id": "js_04", "category": "JavaScript", "track": "JavaScript", "level": "Experienced", "type": "technical",
        "question": "What is the event loop in JavaScript and how do microtasks differ from macrotasks?",
        "ideal_answer": "The event loop processes the call stack and then task queues once it's empty. Microtasks, like promise callbacks, run before macrotasks, like setTimeout callbacks, after the current script finishes, meaning all pending microtasks are drained before the next macrotask runs.",
        "keywords": ["event loop", "microtask", "macrotask", "promise", "settimeout", "call stack"], "min_words": 20,
    },
    {
        "id": "js_05", "category": "JavaScript", "track": "JavaScript", "level": "Experienced", "type": "technical",
        "question": "What is the difference between 'var', 'let', and 'const'?",
        "ideal_answer": "'var' is function-scoped and hoisted with an initial value of undefined, 'let' is block-scoped and not initialized until its declaration line, and 'const' is also block-scoped but cannot be reassigned after initialization, though its contents can still be mutated if it's an object.",
        "keywords": ["var", "let", "const", "block scope", "hoisting", "function scope"], "min_words": 20,
    },
    {
        "id": "js_06", "category": "JavaScript", "track": "JavaScript", "level": "Experienced", "type": "technical",
        "question": "Explain debouncing and throttling and give a use case for each.",
        "ideal_answer": "Debouncing delays executing a function until a certain time has passed since the last call, useful for search-input handlers to avoid firing on every keystroke, while throttling ensures a function runs at most once per fixed interval, useful for scroll or resize event handlers.",
        "keywords": ["debounce", "throttle", "scroll event", "search input", "interval"], "min_words": 20,
    },
]

TRACKS["PHP"] = [
    {
        "id": "php_01", "category": "PHP", "track": "PHP", "level": "Experienced", "type": "technical",
        "question": "What is the difference between include, require, include_once, and require_once in PHP?",
        "ideal_answer": "include and require both insert code from another file, but include only produces a warning on failure while require throws a fatal error, stopping execution. The '_once' variants ensure the file is only included a single time even if called multiple times, preventing redeclaration errors.",
        "keywords": ["include", "require", "include_once", "require_once", "fatal error"], "min_words": 20,
    },
    {
        "id": "php_02", "category": "PHP", "track": "PHP", "level": "Experienced", "type": "technical",
        "question": "How does PHP handle sessions, and how would you secure them?",
        "ideal_answer": "PHP sessions store data server-side and identify users via a session ID cookie. To secure them, I would regenerate the session ID after login, set cookies as HttpOnly and Secure, use HTTPS, set a reasonable session timeout, and validate session data server-side.",
        "keywords": ["session", "session id", "httponly", "secure cookie", "session hijacking"], "min_words": 20,
    },
    {
        "id": "php_03", "category": "PHP", "track": "PHP", "level": "Experienced", "type": "technical",
        "question": "How do you prevent SQL injection in PHP applications?",
        "ideal_answer": "I would use prepared statements with parameterized queries via PDO or mysqli instead of concatenating user input directly into SQL strings, ensuring user input is always treated as data, never executable SQL.",
        "keywords": ["sql injection", "prepared statement", "pdo", "parameterized query"], "min_words": 15,
    },
    {
        "id": "php_04", "category": "PHP", "track": "PHP", "level": "Experienced", "type": "technical",
        "question": "What is the difference between '==' and '===' in PHP, and why does it matter for security?",
        "ideal_answer": "'==' compares values with type juggling, which can cause surprising results like '0e123' == '0e456' evaluating true due to scientific notation parsing, a known issue in hash comparisons, while '===' compares type and value strictly, avoiding these pitfalls, which matters for things like password hash comparisons.",
        "keywords": ["type juggling", "strict comparison", "hash comparison", "==", "==="], "min_words": 20,
    },
    {
        "id": "php_05", "category": "PHP", "track": "PHP", "level": "Experienced", "type": "technical",
        "question": "Explain the autoloading mechanism (e.g. via Composer/PSR-4) in modern PHP.",
        "ideal_answer": "Autoloading automatically loads class files when they're first referenced, without manual require statements, typically configured via Composer following the PSR-4 standard that maps namespaces to directory structures.",
        "keywords": ["autoload", "composer", "psr-4", "namespace"], "min_words": 15,
    },
    {
        "id": "php_06", "category": "PHP", "track": "PHP", "level": "Experienced", "type": "technical",
        "question": "How would you structure a PHP application to separate business logic from presentation (e.g. MVC)?",
        "ideal_answer": "I would follow an MVC pattern, keeping models responsible for data access and business rules, controllers handling request logic and coordinating models/views, and views focused purely on rendering output, keeping logic out of templates.",
        "keywords": ["mvc", "model", "controller", "view", "separation of concerns"], "min_words": 20,
    },
]
