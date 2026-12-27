---
title: "hwlocality_api_error_reporting(3)"
name: "hwlocality_api_error_reporting"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hwlocality_api_error_reporting/"
description: "hwlocality_api_error_reporting – Error reporting in the API"
---

<p>hwlocality_api_error_reporting – Error reporting in the API</p>  <h2>Detailed Description</h2>
<p>Most functions in the hwloc API return an integer value. Unless documentated differently, they return 0 on success and -1 on error. Functions that return a pointer type return NULL on error.</p>

<p>errno will be set to a meaningful value whenever possible. This includes the usual EINVAL when invalid function parameters are passed or ENOMEM when an internal allocation fails. Some specific errno value are also used, for instance for binding errors as documented in <b>CPU binding</b>.</p>

<p>Some modules describe return values of their functions in their introduction, for instance in <b>The bitmap API</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for Hardware Locality (hwloc) from the source code.</p>
