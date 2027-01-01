---
title: "Purple(3)"
name: "purple"
section: "3"
letter: "p"
url: "/docs/linux/man/3-purple/"
description: "Purple – Perl extension to the libpurple instant messenger library."
---

<p>Purple – Perl extension to the libpurple instant messenger library.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Purple;</code></pre><h2>ABSTRACT</h2>
<pre>  This module provides the interface for using perl scripts as plugins
  in libpurple.
</pre> <h2>DESCRIPTION</h2>
<p>This module provides the interface for using perl scripts as plugins in Purple. With this, developers can write perl scripts that can be loaded in Purple as plugins. The scripts can interact with IMs, chats, accounts, the buddy list, libpurple signals, and more.</p>
<p>The API for the perl interface is very similar to that of the Purple C API, which can be viewed at http://developer.pidgin.im/doxygen/ or in the header files in the Purple source tree.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>@accounts = Purple::accounts</dt> 
<dd>Returns a list of all accounts, online or offline.</dd> 
<dt>@chats = Purple::chats</dt> 
<dd>Returns a list of all chats currently open.</dd> 
<dt>@connections = Purple::connections</dt> 
<dd>Returns a list of all active connections.</dd> 
<dt>@conversations = Purple::conversations</dt> 
<dd>Returns a list of all conversations, both IM and chat, currently open.</dd> 
<dt>@conv_windows = Purple::conv_windows</dt> 
<dd>Returns a list of all conversation windows currently open.</dd> 
<dt>@ims = Purple::ims</dt> 
<dd>Returns a list of all instant messages currently open.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Purple C API documentation - http://developer.pidgin.im/doxygen/</p>
<p>Purple website - http://pidgin.im/</p> <h2>AUTHOR</h2>
<p>Christian Hammond, &lt;chipx86@gnupdate.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2003 by Christian Hammond</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the General Public License (GPL). For more information, see http://www.fsf.org/licenses/gpl.txt</p>
