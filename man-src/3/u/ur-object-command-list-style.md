---
title: "UR::Object::Command::List::Style(3)"
name: "ur-object-command-list-style"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-command-list-style/"
description: "UR::Object::Command::List – Fetches and lists objects in different styles."
---

<p>UR::Object::Command::List – Fetches and lists objects in different styles.</p> <h2>SYNOPSIS</h2>
<pre><code> package MyLister;
 use strict;
 use warnings;
 use above "UR";
 class MyLister {
     is =&gt; 'UR::Object::Command::List',
     has =&gt; [
     # add/modify properties
     ],
 };
 1;</code></pre><h2>Provided by the Developer</h2> <h3>subject_class_name (optional)</h3>
<p>The subject_class_name is the class for which the objects will be fetched. It can be specified one of two main ways:</p>
<dl> 
<dt><i>by_the_end_user_on_the_command_line</i></dt> 
<dd>For this do nothing, the end user will have to provide it when the command is run.</dd> 
<dt><i>by_the_developer_in the_class_declartion</i></dt> 
<dd>For this, in the class declaration, add a has key w/ arrayref of hashrefs. One of the hashrefs needs to be subject_class_name. Give it this declaration:  <pre> class MyFetchAndDo {
     is =&gt; 'UR::Object::Command::FetchAndDo',
     has =&gt; [
         subject_class_name =&gt; {
             value =&gt; &lt;CLASS NAME&gt;,
             is_constant =&gt; 1,
         },
     ],
 };
    </pre> </dd>
</dl> <h3>show (optional)</h3>
<p>Add defaults to the show property:</p>

<pre> class MyFetchAndDo {
     is =&gt; 'UR::Object::Command::FetchAndDo',
     has =&gt; [
         show =&gt; {
             default_value =&gt; 'name,age', 
         },
     ],
 };
</pre> <h3>helps (optional)</h3>
<p>Overwrite the help_brief, help_synopsis and help_detail methods to provide specific help. If overwiting the help_detail method, use call '_filter_doc' to get the filter documentation and usage to combine with your specific help.</p> <h2>List Styles</h2>
<p>text, csv, html, xml, pretty (inprogress)</p>
