---
title: "App::KGB::Commit(3)"
name: "app-kgb-commit"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-kgb-commit/"
description: "App::KGB::Commit – a single commit"
---

<p>App::KGB::Commit – a single commit</p> <h2>SYNOPSIS</h2>
<pre><code>    my $c = App::KGB::Commit-&gt;new(
        {   id      =&gt; 4536,
            changes =&gt; ["(M)/there"],
            log     =&gt; "fixed /there",
            author  =&gt; "My Self &lt;mself@here.at&gt;",
            branch  =&gt; "trunk",
            module  =&gt; "test",
        }
    );</code></pre><h2>DESCRIPTION</h2>
<p><b>App::KGB::Change</b> encapsulates a single commit. A commit has several properties: an ID, a list of changes, an author, a log message, optionally also a branch and a module.</p> <h2>FIELDS</h2>
<dl> 
<dt><b>id</b></dt> 
<dd>The commit ID that uniquely identifies it in the repository (if applicable).</dd> 
<dt><b>changes</b></dt> 
<dd>An arrayref of App::KGB::Change instances or other objects that behave as strings.</dd> 
<dt><b>author</b></dt> 
 
<dt><b>log</b></dt> 
 
<dt><b>branch</b></dt> 
 
<dt><b>module</b></dt> 

</dl> <h2>CONSTRUCTOR</h2> <h3>new ( { <i>initial field values</i> } )</h3>
<p>Standard constructor. Accepts a hashref with field values.</p> <h2>OVERLOADS</h2>
<dl> 
<dt>stringify</dt> 
<dd>Returns a text representation of the commit object</dd>
</dl>
