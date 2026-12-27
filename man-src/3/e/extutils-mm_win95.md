---
title: "ExtUtils::MM_Win95(3)"
name: "extutils-mm_win95"
section: "3"
letter: "e"
url: "/docs/linux/man/3-extutils-mm_win95/"
description: "ExtUtils::MM_Win95 – method to customize MakeMaker for Win9X"
---

<p>ExtUtils::MM_Win95 – method to customize MakeMaker for Win9X</p> <h2>SYNOPSIS</h2>
<pre><code>  You should not be using this module directly.</code></pre><h2>DESCRIPTION</h2>
<p>This is a subclass of ExtUtils::MM_Win32 containing changes necessary to get MakeMaker playing nice with command.com and other Win9Xisms.</p> <h3>Overridden methods</h3>
<p>Most of these make up for limitations in the Win9x/nmake command shell.</p>
<dl> 
<dt>max_exec_len</dt> 
<dd>Win98 chokes on things like Encode if we set the max length to nmake's max of 2K. So we go for a more conservative value of 1K.</dd> 
<dt>os_flavor</dt> 
<dd>Win95 and Win98 and WinME are collectively Win9x and Win32</dd>
</dl> <h2>AUTHOR</h2>
<p>Code originally inside MM_Win32. Original author unknown.</p>
<p>Currently maintained by Michael G Schwern &quot;schwern@pobox.com&quot;.</p>
<p>Send patches and ideas to &quot;makemaker@perl.org&quot;.</p>
<p>See https://metacpan.org/release/ExtUtils-MakeMaker.</p>
