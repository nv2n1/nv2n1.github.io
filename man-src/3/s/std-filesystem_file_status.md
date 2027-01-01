---
title: "std::filesystem_file_status(3)"
name: "std-filesystem_file_status"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-filesystem_file_status/"
description: "std::filesystem::file_status – Information about a file's type and permissions."
---

<p>std::filesystem::file_status – Information about a file's type and permissions.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fs_dir.h&gt;</code></pre><h3>Public Member Functions</h3><p>file_status (const file_status &amp;) noexcept=default file_status (file_status &amp;&amp;) noexcept=default file_status (file_type __ft, perms __prms=perms::unknown) noexcept file_status &amp; operator= (const file_status &amp;) noexcept=default file_status &amp; operator= (file_status &amp;&amp;) noexcept=default perms permissions () const noexcept void permissions (perms __prms) noexcept file_type type () const noexcept void type (file_type __ft) noexcept</p><h2>Detailed Description</h2>
<p>Information about a file's type and permissions.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
