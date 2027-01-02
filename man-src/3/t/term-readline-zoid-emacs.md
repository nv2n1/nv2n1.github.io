---
title: "Term::ReadLine::Zoid::Emacs(3)"
name: "term-readline-zoid-emacs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-term-readline-zoid-emacs/"
description: "Term::ReadLine::Zoid::Emacs – a readline emacs mode"
---

<p>Term::ReadLine::Zoid::Emacs – a readline emacs mode</p> <h2>SYNOPSIS</h2>
<pre><code>This class is used as a mode under Term::ReadLine::Zoid, see there for usage details.</code></pre><h2>DESCRIPTION</h2>
<p>This mode provides some emacs key-bindings, taking the <a href="/docs/linux/man/1-bash/">bash</a>(1) implementation as a reference.</p>
<p>This module also provides a 'emac_multiline' key map.</p> <h2>KEY MAPPING</h2>
<p>These bindings are additional to those in Term::ReadLine::Zoid which already contains some emacs key bindings.</p>
<dl> 
<dt>escape, ^[ (<i>prefix_meta</i>)</dt> 
 
<dt>meta-f (<i>forward_word</i>)</dt> 
 
<dt>meta-b (<i>backward_word</i>)</dt> 
 
<dt>^X^V (<i>switch_mode_command</i>)</dt> 
<dd>Enter (vi) command mode. Taken from <a href="/docs/linux/man/1-zsh/">zsh</a>(1).</dd> 
<dt>^V, ^Q (<i>quoted_insert</i>)</dt> 
<dd>Insert next key literally, ignoring any key-bindings. <p>WARNING: control or escape chars in the editline can cause unexpected results</p> </dd>
</dl> <h2>TODO</h2>
<p>Get count args right (see bash reference)</p>
<p>A lot more bindings</p>
<p>A emacs multiline mode</p> <h2>AUTHOR</h2>
<p>Jaap Karssenberg (Pardus) &lt;pardus@cpan.org&gt;</p>
<p>Copyright (c) 2004 Jaap G Karssenberg. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>Term::ReadLine::Zoid</p>
