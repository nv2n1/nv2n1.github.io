---
title: "App::Sqitch::Command::checkout(3)"
name: "app-sqitch-command-checkout"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-sqitch-command-checkout/"
description: "App::Sqitch::Command::checkout – Revert, change checkout a VCS branch, and redeploy"
---

<p>App::Sqitch::Command::checkout - Revert, change checkout a VCS branch, and redeploy</p> <h2>Synopsis</h2>
<pre><code>  my $cmd = App::Sqitch::Command::checkout-&gt;new(%params);
  $cmd-&gt;execute;</code></pre><h2>Description</h2>
<p>If you want to know how to use the &quot;checkout&quot; command, you probably want to be reading &quot;sqitch-checkout&quot;. But if you really want to know how the &quot;checkout&quot; command works, read on.</p> <h2>Interface</h2> <h3>Class Methods</h3>
<p><i>&quot;options&quot;</i><i></i></p>

<pre>  my @opts = App::Sqitch::Command::checkout-&gt;options;
</pre>
<p>Returns a list of Getopt::Long option specifications for the command-line options for the &quot;checkout&quot; command.</p> <h3>Instance Methods</h3>
<p><i>&quot;execute&quot;</i><i></i></p>

<pre>  $checkout-&gt;execute;
</pre>
<p>Executes the checkout command.</p> <h2>See Also</h2>
<dl> 
<dt>sqitch-checkout</dt> 
<dd>Documentation for the &quot;checkout&quot; command to the Sqitch command-line client.</dd> 
<dt>sqitch</dt> 
<dd>The Sqitch command-line client.</dd>
</dl> <h2>Authors</h2>
<ul> <li>Ronan Dunklau &lt;ronan@dunklau.fr&gt;</li> <li>David E. Wheeler &lt;david@justatheory.com&gt;</li>
</ul> <h2>License</h2>
<p>Copyright (c) 2012-2026 David E. Wheeler, 2012-2021 iovation Inc.</p>
<p>Copyright (c) 2012-2013 Ronan Dunklau</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
