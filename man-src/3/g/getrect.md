---
title: "getRect(3)"
name: "getrect"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getrect/"
description: "getRect – 获取文字框"
---

<p>getRect – 获取文字框</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyocr.hpp&gt;</code></pre><h3>Classes</h3><p>class kdk::kdkOCR</p><h3>Functions</h3><pre><code>std::vector&lt;std::vector&lt;std::vector&lt;int&gt;&gt;&gt; getRect(const std::string &amp;imagePath);</code></pre><p>Link with -lkyocr.</p><h2>Detailed Description</h2>
<p>The main function of the interface is to obtain the text box.</p>
<p>The argument <i>imagePath</i> is the image file path.</p> <h2>RETURN VALUE</h2>
<p>Returns the coordinate matrix of the text box points and the number of text boxes of type <b>std::vector&lt;std::vector&lt;std::vector&lt;int&gt;&gt;&gt;.</b></p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>getCls</b>().</p> <h2>SEE ALSO</h2>
<p><b>getCls</b>(3).</p>
