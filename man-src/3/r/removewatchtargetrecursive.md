---
title: "removeWatchTargetRecursive(3)"
name: "removewatchtargetrecursive"
section: "3"
letter: "r"
url: "/docs/linux/man/3-removewatchtargetrecursive/"
description: "removeWatchTargetRecursive – 从监听列表中移除指定的文件"
---

<p>removeWatchTargetRecursive – 从监听列表中移除指定的文件</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyfilewatcher.hpp&gt;</code></pre><h3>Classes</h3><p>class KYSDK_FILEWATCHER::FileWatcher</p><h3>Functions</h3><pre><code>QStringList removeWatchTargetRecursive(QString url, int maxdepth = 5, int recurType = ALLFILE);</code></pre><p>Link with -lkyfilewatcher.</p><h2>Detailed Description</h2>
<p>The main function of the interface is to remove the specified file from the listening list.</p>
<p>The argument <i>url</i> is the file path.</p>
<p>The argument <i>maxdepth</i> is the maximum depth specified for traversal search.</p>
<p>The argument <i>recurType</i> is the recursive type，which is an enumeration type. The content is as follows:</p>
<p> <br/> enum RecursiveType{ <br/> DIR = 1 &lt;&lt; 0, <br/> REGULAR = 1 &lt;&lt; 1, <br/> HIDDEN = 1 &lt;&lt; 2, <br/> TMPFILE = 1 &lt;&lt; 3, //认为那些以~开头的是临时文件 <br/> ALLFILE = HIDDEN | TMPFILE | DIR | REGULAR <br/> };</p>  <h2>EXAMPLES</h2>
<pre>#include &lt;QCoreApplication&gt;
#include &lt;QDebug&gt;
#include &quot;libkyfilewatcher.hpp&quot;
using namespace KYSDK_FILEWATCHER;
int main(int argc, char *argv[])
{
    KYSDK_FILEWATCHER::FileWatcher watcher;
    watcher.addWatchTargetRecursive(&quot;/home/kylin/&quot;, PERIODIC, ALL, 3, REGULAR);
    getchar();
//    qDebug() &lt;&lt; &quot;update attr test&quot;;
//    watcher.updateWatchTargetAttribute(&quot;/data/testcode/test.c&quot;, DELETE);
//    getchar();
//    qDebug() &lt;&lt; &quot;re-add test&quot;;
//    watcher.addWatchTarget(&quot;/data/testcode/test.c&quot;, PERIODIC, ALL);
//    getchar();
//    qDebug() &lt;&lt; &quot;update oneshot test&quot;;
//    watcher.updateWatchTargetType(&quot;/data/testcode/test.c&quot;, ONESHOT);
//    getchar();
//    qDebug() &lt;&lt; &quot;remove target test&quot;;
//    watcher.removeWatchTarget(&quot;/data/testcode/test.c&quot;);
//    getchar();
    watcher.clearWatchList();
    return 0;
}</pre> <h2>CONFORMING TO</h2>
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>addWatchTargetRecursive</b>(), <b>addWatchTargetListRecursive</b>(), <b>clearWatchList</b>(), <b>pauseWatcher</b>() and <b>restartWatcher</b>().</p> <h2>SEE ALSO</h2>
<p><b>addWatchTargetRecursive</b>(3), <b>addWatchTargetListRecursive</b>(3), <b>clearWatchList</b>(3), <b>pauseWatcher</b>(3) and <b>restartWatcher</b>(3).</p>
