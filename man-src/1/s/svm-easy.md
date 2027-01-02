---
title: "svm-easy(1)"
name: "svm-easy"
section: "1"
letter: "s"
url: "/docs/linux/man/1-svm-easy/"
description: "svm-easy – an automatic script for LIBSVM"
---

<p>svm-easy – an automatic script for LIBSVM</p>
 <h2>SYNOPSIS</h2>
<pre><code>svm-easy training_file [ testing_file ]</code></pre><h2>DESCRIPTION</h2>
<p><b>svm-easy</b> is an automatic script for LIBSVM. It will execute <b>svm-scale</b>(1) and <b>svm-train</b>(1) with default parameters. If the <i>testing_file</i> is specified, <b>svm-predict</b>(1) will also be used.</p>
 <h2>FILES</h2>
<p>See <b>svm-train</b>(1) for the format of <i>traning_file</i> and <i>testing_file</i></p>
 <h2>EXAMPLES</h2>
<dl> 
 
<dd>svm-easy train.2</dd> 
 
<dd>svm-easy train.3 test.3  </dd>
</dl> <h2>BUGS</h2>
<p>Please report bugs to the Debian BTS.</p> <h2>AUTHOR</h2>
<p>Chih-Chung Chang, Chih-Jen Lin &lt;cjlin@csie.ntu.edu.tw&gt;, Chen-Tse Tsai &lt;ctse.tsai@gmail.com&gt; (packaging)</p> <h2>SEE ALSO</h2>
<p><b>svm-train</b>(1), <b>svm-predict</b>(1), <b>svm-scale</b>(1)</p>
