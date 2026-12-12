---

title: "fedora-create-review(1)"
name: "fedora-create-review"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fedora-create-review/"
description: "fedora-create-review – Automatically create RPM review request for Fedora."
---

<p> fedora-create-review &#8211; Automatically create RPM review request for Fedora. </p>
<h2>SYNOPSIS</h2>
<p> <code>fedora-create-review</code> &lt;specfile&gt; &lt;srpmfile&gt; </p>
<h2>DESCRIPTION</h2>
<p> This tool create review request for rpm packages for Fedora. It starts a scratch build on koji, upload your file onto fedorapeople, create the review request and add a comment that the scratch-build on koji was successful. </p>
<h2>USAGE</h2>
<p> This program creates RPM review request for Fedora.</p>
<dl>
<dd>fedora-create-review &lt;specfile&gt; &lt;srpmfile&gt; </dd>
<p> This will start a build on koji using the given srpmfile. If the build is successful, both file will be uploaded onto fedorapeople. Finally, the review request is generated and a comment is added on the bug about the successful scratch-build. </p>
</dl>
<h2>OPTIONS</h2>
<p> <code>--user</code><br/>
&nbsp;FAS user name. </p>
<p> <code>--rename-request</code><br/>
&nbsp;To create a rename request instead of a review request. </p>
<p> <code>--koji-target</code><br/>
&nbsp;Specify the target for the scratch build. Defaults to rawhide.&nbsp;<br/>
&nbsp;The list of targets can be obtained using&nbsp;`koji list-targets`. </p>
<p> <code>--no-scratch-build</code><br/>
&nbsp;To skip the scratch build but still create the review. </p>
<p> <code>--debug</code><br/>
&nbsp;Provides a more detailed output of what&#8217;s going on. </p>
<p> <code>--test</code><br/>
&nbsp;Create the review on a test bugzilla instance instead of the official one. </p>
<h2>FILES</h2>
<p> <i>$HOME/.config/fedora-create-review</i></p>
<dl>
<dd> User configuration files for fedora-create-review</dd></dl>
<h2>AUTHORS</h2>
<p>&nbsp;&nbsp;Original author: Pierre-Yves Chibon&nbsp;&lt;pingou [at] pingoured.fr&gt; </p>
<p>&nbsp;&nbsp;Developers:<br/>
Pierre-Yves Chibon&nbsp;&lt;pingou [at] pingoured.fr&gt;<br/>
Stanislav Ochotnicky&nbsp;&lt;sochotnicky [at] redhat.com&gt; </p>
<p>&nbsp;&nbsp;For a list of all contributors see AUTHORS file </p>
<p> No known bugs at this time </p>
