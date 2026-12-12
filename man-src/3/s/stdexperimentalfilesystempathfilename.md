---
title: "stdexperimentalfilesystempathfilename(3)"
name: "stdexperimentalfilesystempathfilename"
section: "3"
letter: "s"
url: "/docs/linux/man/3-stdexperimentalfilesystempathfilename/"
description: "std::experimental::filesystem::path::filename - std::experimental::filesystem::path::filename"
---

std::experimental::filesystem::path::filename - std::experimental::filesystem::path::filename

<h2>Synopsis</h2>

path filename() const; (filesystem TS) 
Returns the filename component of the path. 
Equivalent to empty() ? path() : *--end(). 

<h2>Parameters</h2>

<i>(none)</i>

<h2>Return value</h2>

The filename identified by the path. 

<h2>Exceptions</h2>

<i>(none)</i>

<h2>Example</h2>

// Run this code <pre><code>#include &lt;iostream&gt;
#include &lt;experimental/filesystem&gt;
namespace fs = std::experimental::filesystem;
int main()
{
    std::cout &lt;&lt; fs::path(&quot;/foo/bar.txt&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;/foo/.bar&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;/foo/bar/&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;/foo/.&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;/foo/..&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;.&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;..&quot;).filename() &lt;&lt; '\n'
              &lt;&lt; fs::path(&quot;/&quot;).filename() &lt;&lt; '\n';
}
</code></pre>

<h2>Output:</h2>

&nbsp;&nbsp;&quot;bar.txt&quot; 
&nbsp;&nbsp;&quot;.bar&quot; 
&nbsp;&nbsp;&quot;.&quot; 
&nbsp;&nbsp;&quot;.&quot; 
&nbsp;&nbsp;&quot;..&quot; 
&nbsp;&nbsp;&quot;.&quot; 
&nbsp;&nbsp;&quot;..&quot; 
&nbsp;&nbsp;&quot;/&quot;

<h2>See also</h2>

&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;returns the file extension path component 
extension <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;returns the stem path component 
stem <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;replaces the last path component with another path 
replace_filename <i>(public member function)</i> 
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;checks if the corresponding path element is not empty 
has_filename <i>(public member function)</i> 
