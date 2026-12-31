---

title: "setup(1)"
name: "setup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-setup/"
description: "setup – graphical setup program for the esp package manager"
---

<p>setup – graphical setup program for the esp package manager</p> <h2>SYNOPSIS</h2>
<pre><code>setup [ directory ]</code></pre><h2>DESCRIPTION</h2>
<p><b><a href="/docs/linux/man/1-setup/">setup</a></b>(1) provides a graphical installation interface for EPM-generated portable installation packages. It presents a step-by-step dialog for collecting a list of packages to install and accepting any license agreements for those packages.</p>
<p><b>setup</b> searches for products in the current directory or the directory specified on the command-line.</p> <h2>INSTALLATION TYPES</h2>
<p>The default type of installation is &quot;custom&quot;. That is, users will be able to select from the list of products and install them.</p>
<p><b>setup</b> also supports other types of installations. The <i>setup.types</i> file, if present, defines the other installation types.</p> <h2>SEE ALSO</h2>
<p><b>epm</b>(1), <b>setup.types</b>(5).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2020 by Michael R Sweet, All Rights Reserved. Copyright © 2020 by Jim Jagielski, All Rights Reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p> <br/> http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
