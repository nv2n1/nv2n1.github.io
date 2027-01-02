---
title: "UR::Object::Command::FetchAndDo(3)"
name: "ur-object-command-fetchanddo"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ur-object-command-fetchanddo/"
description: "UR::Object::Command::FetchAndDo – Base class for fetching objects and then performing a function on/with them."
---

<p>UR::Object::Command::FetchAndDo – Base class for fetching objects and then performing a function on/with them.</p> <h2>SYNOPSIS</h2>
<pre><code> package MyFecthAndDo;
 use strict;
 use warnings;
 use above "UR";
 class MyFecthAndDo {
     is =&gt; 'UR::Object::Command::FetchAndDo',
     has =&gt; [
     # other properties...
     ],
 };
 sub _do { # required
    my ($self, $iterator) = @_;
    while (my $obj = $iterator-&gt;next) {
        ...
    }
    return 1;
 }
 
 1;</code></pre><h2>Provided by the Developer</h2> <h3>_do (required)</h3>
<p>Implement this method to 'do' unto the iterator. Return true for success, false for failure.</p>

<pre> sub _do {
    my ($self, $iterator) = @_;
    while (my $obj = $iterator-&gt;next) {
        ...
    }
    return 1;
 }
</pre> <h3>subject_class_name (optional)</h3>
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
</dl> <h3>helps (optional)</h3>
<p>Overwrite the help_brief, help_synopsis and help_detail methods to provide specific help. If overwiting the help_detail method, use call '_filter_doc' to get the filter documentation and usage to combine with your specific help.</p>
