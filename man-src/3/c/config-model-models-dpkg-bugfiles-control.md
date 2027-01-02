---
title: "Config::Model::models::Dpkg::BugFiles::Control(3)"
name: "config-model-models-dpkg-bugfiles-control"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-models-dpkg-bugfiles-control/"
description: "Config::Model::models::Dpkg::BugFiles::Control – Configuration class Dpkg::BugFiles::Control"
---

<p>Config::Model::models::Dpkg::BugFiles::Control – Configuration class Dpkg::BugFiles::Control</p> <h2>DESCRIPTION</h2>
<p>Configuration classes used by Config::Model</p> <h2>Elements</h2> <h3>report-with</h3>
<p>Often programs are distributed across several different packages, for example an upstream package 'foo' may be packaged in Debian as foo, libfoo, foo-common and foo-data. In such cases it can be useful to include related package information in bugreports, to minimise the need for 'moreinfo' requests to the submitter :) This is done by adding a &quot;report-with&quot; header to the control file::</p>

<pre>        report-with: foo libfoo foo-common foo-data
</pre>
<p>Package information will be added to the bug report for each extra package listed.</p>
<p>See README.developers &lt;https://anonscm.debian.org/cgit/reportbug/reportbug.git/tree/doc/README.developers&gt; for details. <i> Optional. Type uniline. </i></p> <h3>package-status</h3>
<p>request that the status information for other packages (that are not dependencies or recommendations) be included with the report.</p>
<p>See README.developers &lt;https://anonscm.debian.org/cgit/reportbug/reportbug.git/tree/doc/README.developers&gt; for details. <i> Optional. Type uniline. </i></p> <h3>Submit-As</h3>
<p>The package maintainer can control to which packages bug reports are submitted, by setting the Package: field of the bug report. This will be mainly used to redirect bugs in packages coming from a single source to where the maintainer likes to have them. See README.developers &lt;https://anonscm.debian.org/cgit/reportbug/reportbug.git/tree/doc/README.developers&gt; for details. <i> Optional. Type uniline. </i></p> <h3>Send-To</h3>
<p>Packages not distributed by Debian can take advantage of reportbug utility too with this parameter. For instance:</p>

<pre>        Send-To: bugs.myproject.com
</pre>
<p>``reportbug`` will add ``submit@` ``quiet@`` or ``maintonly@`` to form the address the bug report mail is send to.</p>
<p>(Note: you probably should use dpkg's support for Origin and Bugs tags in lieu of this support.)</p>
<p>See README.developers &lt;https://anonscm.debian.org/cgit/reportbug/reportbug.git/tree/doc/README.developers&gt; for details. <i> Optional. Type uniline. </i></p> <h2>SEE ALSO</h2>
<dl> 
<dt>•</dt> 
<dd>cme</dd>
</dl>
