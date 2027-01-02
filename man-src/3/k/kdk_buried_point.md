---
title: "kdk_buried_point(3)"
name: "kdk_buried_point"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kdk_buried_point/"
description: "kdk_buried_point – 上传埋点数据"
---

<p>kdk_buried_point – 上传埋点数据</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkydiagnostics.h&gt;</code></pre><h3>Functions</h3><h3>int kdk_buried_point (char * appName, char * messageType, <b>KBuriedPoint</b> * data, int length)</h3><p>上传埋点数据</p><p>Parameters</p><pre><code>appName : 包名
messageType : 消息类型
data : 埋点数据数组
typedef struct {
const char *key;
const char *value;
} KBuriedPoint;
length : 数组长度</code></pre><p>Return values</p><p>0 : 成功 -1 : 失败</p><p>Link with -lkydiagnostics.</p><h2>Detailed Description</h2>
<p>接口的主要功能是上传埋点数据</p> <h2>EXAMPLES</h2>
<pre>#include &lt;stdio.h&gt;
#include &quot;libkydiagnostics.h&quot;
int main(void)
{
    char appName[] = &quot;kylin-font-viewer&quot;;
    char messageType[] = &quot;FunctionType&quot;;
    KBuriedPoint pt[2];
    pt[0].key = &quot;testkey&quot;;
    pt[0].value = &quot;testvalue&quot;;
    pt[1].key = &quot;testkey1&quot;;
    pt[1].value = &quot;testvalue1&quot;;
    if (kdk_buried_point(appName , messageType , pt , 2)) {
        printf(&quot;buried point fail !0);
        return -1;
    }
    printf(&quot;buried point success !0);
    return 0;
}</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification.</p> <h2>SEE ALSO</h2>
<p><b>libkydiagnostics</b>(3).</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libkydiagnostics.h from the source code.</p>
