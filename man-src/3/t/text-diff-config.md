---
title: "Text::Diff::Config(3)"
name: "text-diff-config"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-diff-config/"
description: "Text::Diff::Config – global configuration for Text::Diff (as a separate module)."
---

<p>Text::Diff::Config – global configuration for Text::Diff (as a separate module).</p> <h2>SYNOPSIS</h2>
<pre><code>  use Text::Diff::Config;
  
  $Text::Diff::Config::Output_Unicode = 1;</code></pre><h2>DESCRIPTION</h2>
<p>This module configures Text::Diff and its related modules. Currently it contains only one global variable $Text::Diff::Config::Output_Unicode which is a boolean flag, that if set outputs unicode characters as themselves without escaping them as &quot; \x{HHHH} &quot; first.</p>
<p>It is initialized to the value of  $ENV{DIFF_OUTPUT_UNICODE} , but can be set to a different value at run-time, including using local.</p> <h2>AUTHOR</h2>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p> <h2>LICENSE</h2>
<p>Copyright 2010, Shlomi Fish.</p>
<p>This file is licensed under the MIT/X11 License: &lt;http://www.opensource.org/licenses/mit-license.php&gt;.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p> <h2>NAME</h2>
<p>Text::Diff::Config - global configuration for Text::Diff (as a separate module).</p> <h2>SYNOPSIS</h2>
<pre>  use Text::Diff::Config;
  
  $Text::Diff::Config::Output_Unicode = 1;
</pre> <h2>DESCRIPTION</h2>
<p>This module configures Text::Diff and its related modules. Currently it contains only one global variable $Text::Diff::Config::Output_Unicode which is a boolean flag, that if set outputs unicode characters as themselves without escaping them as &quot; \x{HHHH} &quot; first.</p>
<p>It is initialized to the value of  $ENV{DIFF_OUTPUT_UNICODE} , but can be set to a different value at run-time, including using local.</p> <h2>AUTHOR</h2>
<p>Shlomi Fish, &lt;http://www.shlomifish.org/&gt; .</p> <h2>LICENSE</h2>
<p>Copyright 2010, Shlomi Fish.</p>
<p>This file is licensed under the MIT/X11 License: &lt;http://www.opensource.org/licenses/mit-license.php&gt;.</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
