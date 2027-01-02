---
title: "BSON::Binary(3)"
name: "bson-binary"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson-binary/"
description: "BSON::Binary – Legacy BSON type wrapper for binary data (DEPRECATED)"
---

<p>BSON::Binary – Legacy BSON type wrapper for binary data (DEPRECATED)</p> <h2>VERSION</h2>
<p>version v1.12.2</p> <h2>DESCRIPTION</h2>
<p>This module has been deprecated as it was horribly inefficient (unpacking binary data to individual single-byte elements of an array!) and had a weird API that was not compatible with the existing MongoDB Binary wrapper implementation on CPAN.</p>
<p>You are strongly encouraged to use BSON::Bytes instead.</p> <h2>AUTHORS</h2>
<ul> <li>David Golden &lt;david@mongodb.com&gt;</li> <li>Stefan G. &lt;minimalist@lavabit.com&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is Copyright (c) 2020 by Stefan G. and MongoDB, Inc.</p>
<p>This is free software, licensed under:</p>

<pre>  The Apache License, Version 2.0, January 2004
</pre>
