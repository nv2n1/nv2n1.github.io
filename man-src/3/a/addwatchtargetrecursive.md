---
title: "addWatchTargetRecursive(3)"
name: "addwatchtargetrecursive"
section: "3"
letter: "a"
url: "/docs/linux/man/3-addwatchtargetrecursive/"
description: "addWatchTargetRecursive – 增加需要监听的文件路径，对于目录，默认启用递归监听子目录"
---

<p>addWatchTargetRecursive – 增加需要监听的文件路径，对于目录，默认启用递归监听子目录</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libkyfilewatcher.hpp&gt;</code></pre><h3>Classes</h3><p>class KYSDK_FILEWATCHER::FileWatcher</p><h3>Functions</h3><pre><code>QStringList addWatchTargetRecursive(QString url, FileWatcherType type = PERIODIC, int attr = OPEN|CLOSE|MODIFY|DELETE, int maxdepth = 5, int recurType = DIR|REGULAR);</code></pre><p>Link with -lkyfilewatcher.</p><h2>Detailed Description</h2>
<p>The main function of the interface is to add file paths that need to be listened to, and for directories, recursive listening subdirectories are enabled by default.</p>
<p>The argument <i>url</i> is the file path.</p>
<p>The argument <i>type</i> is the file watcher type，which is an enumeration type. The content is as follows:</p>
<p> <br/> enum FileWatcherType{ <br/> ONESHOT = 0, // 仅报送一次事件。请注意事件发生后，监听符号会从监听列表中移除，下次再用需要重新add <br/> PERIODIC, <br/> NEVER <br/> };</p>
<p>The argument <i>attr</i> is the file watcher attribute，which is an enumeration type. The content is as follows:</p>
<p> <br/> enum FileWatcherAttribute{ <br/> ACCESS = IN_ACCESS, <br/> CREATE = IN_CREATE, <br/> MODIFY = IN_MODIFY, <br/> DELETE = IN_DELETE | IN_DELETE_SELF, <br/> ATTRIB = IN_ATTRIB, <br/> MOVE = IN_MOVE | IN_MOVE_SELF, <br/> OPEN = IN_OPEN, <br/> CLOSE = IN_CLOSE, <br/> ALL = IN_ALL_EVENTS <br/> };</p>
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
<p>These functions are as per the withdrawn POSIX.1e draft specification. The following functions are Linux extensions: <b>addWatchTargetListRecursive</b>(), <b>removeWatchTargetRecursive</b>(), <b>clearWatchList</b>(), <b>pauseWatcher</b>() and <b>restartWatcher</b>().</p> <h2>SEE ALSO</h2>
<p><b>addWatchTargetListRecursive</b>(3), <b>removeWatchTargetRecursive</b>(3), <b>clearWatchList</b>(3), <b>pauseWatcher</b>(3) and <b>restartWatcher</b>(3).</p>
