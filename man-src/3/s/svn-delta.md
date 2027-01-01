---
title: "SVN::Delta(3)"
name: "svn-delta"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-delta/"
description: "SVN::Delta – Subversion delta functions"
---

<p>SVN::Delta – Subversion delta functions</p> <h2>SYNOPSIS</h2>
<pre><code>    require SVN::Core;
    require SVN::Repos;
    require SVN::Delta;
    # driving an editor
    my $editor = SVN::Delta::Editor-&gt;
        new(SVN::Repos::get_commit_editor($repos, "file://$repospath",
                                          '/', 'root', 'FOO', \&amp;committed));
    my $rootbaton = $editor-&gt;open_root(0);
    my $fbaton = $editor-&gt;add_file('filea', $rootbaton,
                                   undef, -1);
    my $ret = $editor-&gt;apply_textdelta($fbaton, undef);
    SVN::TxDelta::send_string("FILEA CONTENT", @$ret);
    # implement an editor in perl
    SVN::Repos::dir_delta($root1, $path, undef,
                          $root2, $path,
                          SVN::Delta::Editor-&gt;new(_debug=&gt;1),
                          1, 1, 0, 1</code></pre><h2>DESCRIPTION</h2>
<p>SVN::Delta wraps delta related function in subversion. The most important one is SVN::Delta::Editor, the interface for describing tree deltas. by default SVN::Delta::Editor relays method calls to its internal member &quot;_editor&quot;, which could either be an editor in C (such as the one you get from get_commit_editor), or another SVN::Delta::Editor object.</p> <h2>SVN::Delta::Editor</h2> <h3>Driving Editors</h3>
<p>If you want to drive a native editor (such as commit_editor obtained by SVN::Repos::get_commit_editor), create a SVN::Delta::Editor object with the native editor/baton pair. The object will then be ready to use and its method calls will be relayed to the native editor.</p> <h3>Implementing Editors</h3>
<p>If you want to implement an editor, subclass SVN::Delta::Editor and implement the editors callbacks. see the METHODS section below.</p> <h3>CONSTRUCTOR - new(...)</h3>
<dl> 
<dt>new($editor, $editor_baton)</dt> 
<dd>Link to the native editor</dd>
</dl>
<p>You can also pass a hash array to new:</p>
<dl> 
<dt>_debug</dt> 
<dd>Turn on debug.</dd> 
<dt>_editor</dt> 
<dd>An arrayref of the editor/baton pair or another SVN::Delta::Editor object to link with.</dd>
</dl> <h3>METHODS</h3>
<p>Please consult the svn_delta.h section in the Subversion API. Member functions of svn_delta_editor_t could be called as methods of SVN::Delta::Editor objects, with the edit_baton omitted. The pool is also optional.</p>
<p>If you are subclassing, the methods take exactly the same arguments as the member functions (note that void ** are returned data though as throughout the perl bindings), with the edit_baton omitted.</p> <h2>BUGS</h2>
<p>Functions returning editor/baton pair should really be typemapped to a SVN::Delta::Editor object.</p> <h2>AUTHORS</h2>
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
