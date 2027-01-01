---
title: "setup.types(5)"
name: "setup-types"
section: "5"
letter: "s"
url: "/docs/linux/man/5-setup-types/"
description: "setup.types – epm gui setup types file format."
---

<p>setup.types – epm gui setup types file format.</p> <h2>DESCRIPTION</h2>
<p>The EPM <b><a href="/docs/linux/man/1-setup/">setup</a></b>(1) program normally presents the user with a list of software products to install, which is called a &quot;custom&quot; software installation.</p>
<p>If a file called <i>setup.types</i> is present in the package directory, the user will instead be presented with a list of installation types. Each type has an associated product list which determines the products that are installed by default. If a type has no products associated with it, then it is treated as a custom installation and the user is presented with a list of packages to choose from.</p> <h2>FILE FORMAT</h2>
<p>The <i>setup.types</i> file is an ASCII text file consisting of type and product lines. Comments can be inserted by starting a line with the pound sign (#). Each installation type is defined by a line starting with the word TYPE. Products are defined by a line starting with the word INSTALL:</p>
<pre>    TYPE Typical End-User Configuration
    INSTALL foo
    INSTALL foo-help
    TYPE Typical Developer Configuration
    INSTALL foo
    INSTALL foo-help
    INSTALL foo-devel
    INSTALL foo-examples
    TYPE Custom Configuration</pre>
<p>In the example above, three installation types are defined. Since the last type includes no products, the user will be presented with the full list of products to choose from.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-epm/">epm</a></b>(1), <b><a href="/docs/linux/man/1-setup/">setup</a></b>(1).</p> <h2>COPYRIGHT</h2>
<p>Copyright © 1999-2020 by Michael R Sweet, All Rights Reserved. Copyright © 2020 by Jim Jagielski, All Rights Reserved.</p>
<p>Licensed under the Apache License, Version 2.0 (the &quot;License&quot;); you may not use this file except in compliance with the License. You may obtain a copy of the License at</p>
<p> <br/> http://www.apache.org/licenses/LICENSE-2.0</p>
<p>Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on an &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.</p>
