---
title: "SVN::Base(3)"
name: "svn-base"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-base/"
description: "SVN::Base – Base class for importing symbols for svn modules"
---

<p>SVN::Base – Base class for importing symbols for svn modules</p> <h2>SYNOPSIS</h2>
<pre><code>    # Load the svn_ra_* functions into the SVN::Ra namespace.
    package SVN::Ra;
    use SVN::Base qw(Ra svn_ra_);
    # Load svn_config_t structure accessors in the magic namcespace
    # provided by swig, so we could use it returned by other functions
    package _p_svn_config_t;
    use SVN::Base qw(Core svn_config_);</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Base is a module importing the subversion perl bindings raw symbols created by swig, into proper namespace and make them easier to use.</p>
<p>It will also find the accessors for members of a C struct, create an simpler accessor function like &quot;$data-&gt;field()&quot; and &quot;$data-&gt;field($new_value)&quot;.</p>
<p>Once you understand the convention of subversion functions in perl bindings, you could look at the subversion api and write them in perl. The API is available in the source header files or online at &lt;https://subversion.apache.org/docs/api/latest/&gt;.</p> <h2>INTERNALS</h2>
<p>The perl bindings of swig wraps raw functions into different perl modules, for example, SVN::_Core, SVN::_Repos. Upon import, SVN::Base bootstrap the requested module if it's not yet loaded, and iterate over the symbols provided in that module, it them puts the function with prefix trimmed in the namespace of the caller for this import.</p>
<p>The 3rd through the last parameter is a list of symbol endings that you wish for SVN::Base not to import into your namespace. This is useful for cases where you may want to import certain symbols differently than normally.</p> <h2>CAVEATS</h2>
<p>SVN::Base consider a function as structure member accessor if it is postfixed ``_get'' or ``_set''. Real functions with this postfixes will need extra handling.</p> <h2>AUTHORS</h2>
<p>Chia-liang Kao &lt;clkao@clkao.org&gt;</p> <h2>COPYRIGHT</h2>
<pre>    Licensed to the Apache Software Foundation (ASF) under one
    or more contributor license agreements.  See the NOTICE file
    distributed with this work for additional information
    regarding copyright ownership.  The ASF licenses this file
    to you under the Apache License, Version 2.0 (the
    &quot;License&quot;); you may not use this file except in compliance
    with the License.  You may obtain a copy of the License at
      http://www.apache.org/licenses/LICENSE-2.0
    Unless required by applicable law or agreed to in writing,
    software distributed under the License is distributed on an
    &quot;AS IS&quot; BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
    KIND, either express or implied.  See the License for the
    specific language governing permissions and limitations
    under the License.
</pre>
