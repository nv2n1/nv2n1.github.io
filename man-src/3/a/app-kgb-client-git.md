---
title: "App::KGB::Client::Git(3)"
name: "app-kgb-client-git"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-client-git/"
description: "App::KGB::Client::Git – Git support for KGB client"
---

<p>App::KGB::Client::Git – Git support for KGB client</p> <h2>SYNOPSIS</h2>
<pre><code>my $c = App::KGB::Client::Git-&gt;new({
...
git_dir =&gt; '/some/where', # defaults to $ENV{GIT_DIR}
old_rev =&gt; 'a7c42f58',
new_rev =&gt; '8b37ed8a', });</code></pre><h2>DESCRIPTION</h2>
<p>App::KGB::Client::Git provides KGB client with knowledge about Git repositories. Its method returns a series of App::KGB::Commit objects, each corresponding to the next commit of the received series.</p> <h2>CONSTRUCTION</h2> <h3>App::KGB::Client::Git-&gt;new( { parameters... } )</h3>
<p>Input data can be given in any of the following ways:</p>
<dl> 
<dt>as parameters to the constructor</dt> 
<dd> <pre>    # a single commit
    my $c = App::KGB::Client::Git-&gt;new({
        old_rev =&gt; '9ae45bc',
        new_rev =&gt; 'a04d3ef',
        refname =&gt; 'master',
    });
    </pre> </dd> 
<dt>as a list of revisions/refnames</dt> 
<dd> <pre>    # several commits
    my $c = App::KGB::Client::Git-&gt;new({
        changesets  =&gt; [
            [ '4b3d756', '62a7c8f', 'master' ],
            [ '7a2fedc', '0d68c3a', 'my'     ],
            ...
        ],
    });
    </pre> <p>All the other ways to supply the changes data is converted internally to this one.</p> </dd> 
<dt>in a file whose name is in the <b>reflog</b> parameter</dt> 
<dd>A file name of &quot;-&quot; means standard input, which is the normal way for Git post-receive hooks to get the data. <p>The file must contain three words separated by spaces on each line. The first one is taken to be the old revision, the second is the new revision and the third is the refname.</p> </dd> 
<dt>on the command line</dt> 
<dd>Useful when testing the KGB client from the command line. If neither <b>old_rev</b>, <b>new_rev</b>, <b>refname</b> nor <b>changesets</b> is given to the constructor, and if @ARGV has exactly three elements, they are taken to be old revision, new revision and refname respectively. Only one commit can be represented on the command line.</dd>
</dl>
<p>In all of the above methods, the location of the <i>.git</i> directory can be given in the <b>git_dir</b> parameter, or it will be taken from the environment variable <b>GIT_DIR</b>.</p> <h3><b>git-config</b> parameters</h3>
<p>The following parameters can be set in the &quot;[kgb]&quot; section of <b><a href="/docs/linux/man/1-git-config/">git-config</a></b>(1). If present, they override the settings in the configuration file and these given on the command line.</p>
<dl> 
<dt>project-id</dt> 
<dd>The project ID. <p>See &quot;project-id&quot; in App::KGB::Client for details.</p> </dd> 
<dt>web-link</dt> 
<dd>See &quot;web-link&quot; in App::KGB::Client for details.</dd> 
<dt>squash-threshold <i>number</i></dt> 
<dd>Unique to Git KGB client. Sets a threshold of the notifications produced for a given branch update. If there are more commits in the update, instead of producing huge amounts of notifications, the commits are &quot;squashed&quot; into one notification per branch with a summary of the changes. <p>The default value is 20.</p> </dd> 
<dt>squash-message-template <i>string</i></dt> 
<dd>A template for construction of squashed messages. See &quot;message-template&quot; in App::KGB::Client for details. <p>The default is &quot;${{module} }${{branch} }${{commit} }${{author-name} }${{log}}&quot;.</p> </dd> 
<dt>tag-squash-threshold <i>number</i></dt> 
<dd>Unique to Git KGB client. Sets a threshold of the notifications produced for tag creations. If there are more tags created in the push, instead of producing huge amounts of notifications, the tags are &quot;squashed&quot; into one notification summarizing the information. <p>The default value is 5.</p> </dd> 
<dt>tag-squash-message-template <i>string</i></dt> 
<dd>A template for construction of squashed tags messages. See &quot;message-template&quot; in App::KGB::Client for details. <p>The default is &quot;${{module} }${{author-name} }${{log}}&quot;.</p> </dd> 
<dt>enable-branch-ff-notification <i>bool</i></dt> 
<dd>Enables notifications about branch updates whose commits have already been reported. Normally this causes a notification like &quot;fast forward&quot; to appear. If you don't like this, set it to false. <p>The default is &quot;true&quot;.</p> </dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>describe_commit</dt> 
<dd>Returns an instance of App::KGB::Change class for each commit. Returns <b>undef</b> when all commits were processed.</dd> 
<dt>format_git_stat <i>text</i></dt> 
<dd>returns a colored version of <i>text</i>, which is expected to be the result of &quot;git diff --shortstat&quot;.</dd>
</dl> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright (c) 2009, 2013 Damyan Ivanov</p>
<p>Based on the shell post-receive hook by Andy Parkins</p>
<p>This file is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston, MA 02110-1301, USA.</p>
