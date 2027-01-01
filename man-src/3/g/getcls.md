---
title: "getCls(3)"
name: "getcls"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getcls/"
description: "getCls – 获取文字内容"
---

<p>getCls – 获取文字内容</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyocr.hpp&gt;</code></pre><h3>Classes</h3><p>class kdk::kdkOCR</p><h3>Functions</h3><pre><code>std::vector&lt;std::string&gt; getCls(const std::string &amp;imagePath, int nums);</code></pre><p>Link with -lkyocr.</p><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain text content.</p>
<p>The argument <i>imagePath</i> is the image file path.</p>
<p>The argument <i>nums</i> is the number of text stacks processed simultaneously.</p> <h2>RETURN VALUE</h2>
<p>Returns the text string in the image of type <b>std::vector&lt;std::string&gt;.</b></p> <h2>EXAMPLES</h2>
<pre>#include &quot;libkyocr.hpp&quot;
#include &quot;iostream&quot;
using namespace kdk;
int main(){
    std::string path = &quot;./222.png&quot;;
    std::string path2 = &quot;./sdsd.png&quot;;
    std::string path3 = &quot;./222.jpg&quot;;
    kdkOCR kd1;
    //std::cout&lt;&lt;&quot;aaaaaaaa&quot;;
    std::vector&lt;std::string&gt; result;
    result=kd1.getCls(path3,4);
    std::cout&lt;&lt;result.size()&lt;&lt;std::endl;
    for(int i=0; i&lt;result.size();i++){
        std::cout&lt;&lt;result[i]&lt;&lt;std::endl;//打印容器的内容
    }
    //kd1.getText(path);
    return 0;
};</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>getRect</b>().</p> <h2>SEE ALSO</h2>
<p><b>getRect</b>(3).</p>
