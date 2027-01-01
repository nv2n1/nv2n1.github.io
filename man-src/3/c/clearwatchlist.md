---
title: "clearWatchList(3)"
name: "clearwatchlist"
section: "3"
letter: "c"
url: "/docs/linux/man/3-clearwatchlist/"
description: "clearWatchList – 清空监听列表"
---

<p>clearWatchList – 清空监听列表</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyfilewatcher.hpp&gt;</code></pre><h3>Classes</h3><p>class KYSDK_FILEWATCHER::FileWatcher</p><h3>Functions</h3><pre><code>void clearWatchList();</code></pre><p>Link with -lkyfilewatcher.</p><h2>Detailed Description</h2>
<p>The main function of the interface is to clear listening list.</p> <h2>RETURN VALUE</h2>
<p>No return value</p> <h2>EXAMPLES</h2>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>addWatchTargetRecursive</b>(), <b>addWatchTargetListRecursive</b>(), <b>removeWatchTargetRecursive</b>(), <b>pauseWatcher</b>() and <b>restartWatcher</b>().</p> <h2>SEE ALSO</h2>
<p><b>addWatchTargetRecursive</b>(3), <b>addWatchTargetListRecursive</b>(3), <b>removeWatchTargetRecursive</b>(3), <b>pauseWatcher</b>(3) and <b>restartWatcher</b>(3).</p>
