---
title: "slmprune(1)"
name: "slmprune"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slmprune/"
description: "slmprune – prune the back-off language model to a reasonable size"
---

<p>slmprune – prune the back-off language model to a reasonable size</p> <h2>SYNOPSIS</h2>
<pre><code>slmprune input_slm result_slm cut_option num...</code></pre><h2>DESCRIPTION</h2>
<p>This program uses entropy-based method to prune the size of back-off language model '<i>input_slm</i>' to a specific size and write to '<i>result_slm</i>'.</p>
<p>the third parameter <i>cut_option</i> can be [<b>R</b>|<b>C</b>]. It means the following numbers is the number for (<b>R</b>)eserve or (<b>C</b>)ut. If (<b>C</b>)ut, the num[k] means how many items in level K would be cut. If (<b>R</b>)eserve, num[k] means how many item would be reserved in level k.</p>
<p>Note that we do not ensure that during pruning process, exactly the the given number of items are cut or reserved, because some items may contains high level children, so could not be cut.</p>
<p>Also it's your responsibility to give right number of arguments based on 'input_slm'.</p> <h2>NOTE</h2>
<p>To get information of the back-off language model, try '<b>slminfo</b>'.</p> <h2>AUTHOR</h2>
<p>Originally written by Phill.Zhang &lt;phill.zhang@sun.com&gt;. Currently maintained by Kov.Chai &lt;tchaikov@gmail.com&gt;.</p> <h2>SEE ALSO</h2>
<p><b>slminfo</b>(1), <b>slmthread</b>(1).</p>
