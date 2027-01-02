---
title: "async-json-rpc-server(1)"
name: "async-json-rpc-server"
section: "1"
letter: "a"
url: "/docs/linux/man/1-async-json-rpc-server/"
description: "ajsonrpc – ajsonrpc Documentation"
---

<p>ajsonrpc – ajsonrpc Documentation</p> <dl> 
<dt><b>Source code</b></dt> 
<dd>&lt;https://github.com/pavlov99/ajsonrpc&gt;</dd>
</dl><h2>CONTENTS</h2> <h3>Differences: ajsonrpc vs json-rpc</h3>
<p><i>ajsonrpc</i> is a successor of json-rpc &lt;https://github.com/pavlov99/json-rpc&gt; library. It is written by the same team of developers and aims to keep as much compatibility between two libraries as possible.</p>
<p>While json-rpc was written to support both JSON-RPC 1.1 and JSON-RPC 2.0 as well as a wide range of Python implementations 2.6, 2.7, 3.2+, ajsonrpc focuses on modern Python 3.5+ features and only supports JSON-RPC 2.0. Some of the new features used in ajsonrpc:</p> <ul> <li>Async/Await syntax</li> <li>Low level asyncio protocol implementation</li> <li>Type Annotation</li>
</ul><p>Detailed differences:</p> <ul> <li>request/response renaimed to JSONRPCReqest and JSONRPCResponse as there is no support for previous protocol versions.</li> <li>request/response/error classes were moved to core module.</li> <li>Use <i>id</i> instead of <i>_id</i></li> <li>Drop JSONRPCBatchRequest and JSONRPCBatchResponse objects. Manager could handle batch requests without a need of special classes.</li> <li>Manager by default accepts request and returns response coroutine instead of accepting string and returning string.</li>
</ul><h2>Author</h2>
<p>Kirill Pavlov</p> <h2>Copyright</h2>
<p>2019, Kirill Pavlov</p>
