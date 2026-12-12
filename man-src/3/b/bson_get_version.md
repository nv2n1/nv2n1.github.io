---

title: "bson_get_version(3)"
name: "bson_get_version"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_get_version/"
description: "bson_get_version() - A string representation of Libbson's version, formatted something like \"1.2.3\" or \"1.2.3-dev\"."
---

bson_get_version() - A string representation of Libbson's version, formatted something like &quot;1.2.3&quot; or &quot;1.2.3-dev&quot;.

<h2>SYNOPSIS</h2>

 

 <pre><code>
const char *
bson_get_version(void);
</code></pre> 

<h2>DESCRIPTION</h2>

 

 A string representation of Libbson's version, formatted something like &quot;1.2.3&quot; or &quot;1.2.3-dev&quot;. 

<h2>RETURNS</h2>

 

 A string you must not modify or free. 

 

<h2>COLOPHON</h2>

 This page is part of libbson. Please report any bugs at <a rel="nofollow" HREF="https://jira.mongodb.org/browse/CDRIVER.">https://jira.mongodb.org/browse/CDRIVER.</a>
