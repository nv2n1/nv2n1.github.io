---
title: "mongoc_server_api_t(3)"
name: "mongoc_server_api_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_server_api_t/"
description: "A versioned API to use for connections."
---

<p>A versioned API to use for connections.</p> <h2>SYNOPSIS</h2>
<p>Used to specify which version of the MongoDB server's API to use for driver connections.</p><p>The server API type takes a mongoc_server_api_version_t. It can optionally be strict about the list of allowed commands in that API version, and can also optionally provide errors for deprecated commands in that API version.</p><p>A mongoc_server_api_t can be set on a client, and will then be sent to MongoDB for most commands run using that client.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
