---
title: "Tk::CodeText(3)"
name: "tk-codetext"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-codetext/"
description: "Tk::CodeText – a TextUndo widget with syntax highlighting capabilities"
---

<p>Tk::CodeText – a TextUndo widget with syntax highlighting capabilities</p> <h2>SYNOPSIS</h2>
<pre><code> use Tk;
 require Tk::CodeText;
 my $m = new MainWindow;
 my $e = $m-&gt;Scrolled('CodeText',
    -disablemenu =&gt; 1,
    -syntax =&gt; 'Perl',
    -scrollbars =&gt; 'se',
 )-&gt;pack(-expand =&gt; 1, -fill =&gt; 'both');
 $m-&gt;configure(-menu =&gt; $e-&gt;menu);
 $m-&gt;MainLoop;</code></pre><h2>DESCRIPTION</h2>
<p>Tk::CodeText inherits Tk::TextUndo and all its options and methods. Besides syntax highlighting, methods are provided for commenting and uncommenting as well as indenting and unindenting a selected area, matching pairs of braces, brackets and brackets and curlies and automatic indenting of new lines.</p>
<p>Syntax highlighting is done through a plugin approach. Adding languages is a matter of writing plugin modules. Theoretically this is not limited to programming languages. The plugin approach could also provide the possibility for grammar or spell checking in spoken languages.</p>
<p>Currently there is support for <b>Bash</b>, <b>HTML</b>, <b>Perl</b>, <b>Pod</b>, and <b>Xresources</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt>Name: <b>autoindent</b></dt> 
 
<dt>Class: <b>Autoindent</b></dt> 
 
<dt>Switch: <b>-autoindent</b></dt> 
<dd>Boolean, when you press the enter button, should the next line begin at the same position as the current line or not. By default <b>false</b>.</dd> 
<dt>Name: <b>commentchar</b></dt> 
 
<dt>Class: <b>Commentchar</b></dt> 
 
<dt>Switch: <b>-commentchar</b></dt> 
<dd>By default &quot;#&quot;.</dd> 
<dt>Name: <b>disablemenu</b></dt> 
 
<dt>Class: <b>Disablemenu</b></dt> 
 
<dt>Switch: <b>-disablemenu</b></dt> 
<dd>Boolean, by default 0. In case you don't want the menu under the right mouse button to pop up.</dd> 
<dt>Name: <b>indentchar</b></dt> 
 
<dt>Class: <b>Indentchar</b></dt> 
 
<dt>Switch: <b>-indentchar</b></dt> 
<dd>By default &quot;\t&quot;.</dd> 
<dt>Name: <b>match</b></dt> 
 
<dt>Class: <b>Match</b></dt> 
 
<dt>Switch: <b>-match</b></dt> 
<dd>string of pairs for brace/bracket/curlie etc matching. If this description doesn't make anything clear, don't worry, the default setting will:  <pre> '[]{}()'
    </pre> <p>if you don't want matching to be available, simply set it to ''.</p> </dd> 
<dt>Name: <b>matchoptions</b></dt> 
 
<dt>Class: <b>Matchoptions</b></dt> 
 
<dt>Switch: <b>-matchoptions</b></dt> 
<dd>Options list for the tag 'Match'. By default:  <pre> [-background =&gt; 'red', -foreground =&gt; 'yellow']
    </pre> <p>You can also specify this option as a space separated string. Might come in handy for your Xresource files.</p>  <pre> &quot;-background red -foreground yellow&quot;
    </pre> </dd> 
<dt>Name: not available</dt> 
 
<dt>Class: not available</dt> 
 
<dt>Switch <b>-rules</b></dt> 
<dd>Specify the color and font options for highlighting. You specify a list looking a bit like this.  <pre> [
     ['Tagname1', @options1],
     ['Tagname2', @options2],
 ]
    </pre> <p>The names of the tags are depending on the syntax that is highlighted. See the language modules for more information about this data structure.</p> </dd> 
<dt>Name: rulesdir</dt> 
 
<dt>Class: Rulesdir</dt> 
 
<dt>Switch <b>-rulesdir</b></dt> 
<dd>Specify the directory where this widget stores its coloring defenitions. Files in this directory are stored as &quot;HTML.rules&quot;, &quot;Perl.rules&quot; etc. By default it is set to '', which means that when you switch syntax the highlighting rules are not loaded or stored. The hard coded defaults in the language modules will be used.</dd> 
<dt>Name: <b>syntax</b></dt> 
 
<dt>Class: <b>Syntax</b></dt> 
 
<dt>Switch: <b>-syntax</b></dt> 
<dd>Specifies the language for highlighting. At this moment the possible values are <b>None</b>, <b>HTML</b>, <b>Perl</b>, <b>Pod</b> and <b>Xresources</b>. By default <b>None</b> <p>Alternatively it is possible to specify a reference to your independent plugin.</p> </dd> 
<dt>Name: Not available</dt> 
 
<dt>Class: Not available</dt> 
 
<dt>Switch: <b>-updatecall</b></dt> 
<dd>Here you can specify a callback that will be executed whenever the insert cursor has moved or text has been modified, so your application can keep track of position etc. Don't make this callback to heavy, the widget will get sluggish quickly.</dd>
</dl>
<p>There are some undocumented options. They are used internally. It is propably best to leave them alone.</p> <h2>METHODS</h2>
<dl> 
<dt><b>doAutoIndent</b></dt> 
<dd>Checks the indention of the previous line and indents the line where the cursor is equally deep.</dd> 
<dt><b>highlight</b>(<i>$begin</i><i></i>, <i></i><i>$end</i><i></i>);</dt> 
<dd>Does syntax highlighting on the section of text indicated by $begin and $end. $begin and $end are linenumbers not indexes!</dd> 
<dt><b>highlightCheck</b>&gt;(<i>$begin</i><i></i>, <i></i><i>$end</i><i></i>);</dt> 
<dd>An insert or delete has taken place affecting the section of text between $begin and $end. <b>highlightCheck</b> is being called after and insert or delete operation. $begin and $end (again linenumbers, not indexes) indicate the section of text affected. <b>highlightCheck</b> checks what needs to be highlighted again and does the highlighting.</dd> 
<dt><b>highlightLine</b>(<i>$line</i><i></i>);</dt> 
<dd>Does syntax highlighting on linenumber $line.</dd> 
<dt><b>highlightPlug</b></dt> 
<dd>Checks wether the appropriate highlight plugin has been loaded. If none or the wrong one is loaded, it loads the correct plugin. It returns a reference to the plugin loaded. It also checks wether the rules have changed. If so, it restarts highlighting from the beginning of the text.</dd> 
<dt><b>highlightPlugInit</b></dt> 
<dd>Loads and initalizes a highlighting plugin. First it checks the value of the <b>-syntax</b> option to see which plugin should be loaded. Then it checks wether a set of rules is defined to this plugin in the <b>-rules</b> option. If not, it tries to obtain a set of rules from disk using <b>rulesFetch</b>. If this fails as well it will use the hardcoded rules from the syntax plugin.</dd> 
<dt><b>highlightPurge</b>(<i>$line</i><i></i>);</dt> 
<dd>Tells the widget that the text from linenumber $line to the end of the text is not to be considered highlighted any more.</dd> 
<dt><b>highlightVisual</b></dt> 
<dd>Calls <b>visualEnd</b> to see what part of the text is visible on the display, and adjusts highlighting accordingly.</dd> 
<dt><b>linenumber</b>(<i>$index</i><i></i>);</dt> 
<dd>Returns the linenumber part of an index. You may also specify indexes like 'end' or 'insert' etc.</dd> 
<dt><b>matchCheck</b></dt> 
<dd>Checks wether the character that is just before the 'insert'-mark should be matched, and if so should it match forwards or backwards. It then calls <b>matchFind</b>.</dd> 
<dt><b>matchFind</b>(<i>$direction</i><i></i>, <i></i><i>$char</i><i></i>, <i></i><i>$match</i><i></i>, <i></i><i>$start</i><i></i>, <i></i><i>$stop</i><i></i>);</dt> 
<dd>Matches $char to $match, skipping nested $char/$match pairs, and displays the match found (if any).</dd> 
<dt><b>rulesEdit</b></dt> 
<dd>Pops up a window that enables the user to set the color and font options for the current syntax.</dd> 
<dt><b>rulesFetch</b></dt> 
<dd>Checks wether the file  <pre> $text-&gt;cget('-rulesdir') . '/' . $text-&gt;cget('-syntax') . '.rules'
    </pre> <p>exists, and if so attempts to load this as a set of rules.</p> </dd> 
<dt><b>rulesSave</b></dt> 
<dd>Saves the currently loaded rules as  <pre> $text-&gt;cget('-rulesdir') . '/' . $text-&gt;cget('-syntax') . '.rules'
    </pre> </dd> 
<dt><b>selectionComment</b></dt> 
<dd>Comment currently selected text.</dd> 
<dt><b>selectionIndent</b></dt> 
<dd>Indent currently selected text.</dd> 
<dt><b>selectionModify</b></dt> 
<dd>Used by the other <b>selection...</b> methods to do the actual work.</dd> 
<dt><b>selectionUnComment</b></dt> 
<dd>Uncomment currently selected text.</dd> 
<dt><b>selectionUnIndent</b></dt> 
<dd>Unindent currently selected text.</dd>
</dl> <h2>SYNTAX HIGHLIGHTING</h2>
<p>This section is a brief description of how the syntax highlighting process works.</p>
<p><b>Initiating plugin</b></p>
<p>The highlighting plugin is only then initiated when it is needed. When some highlighting needs to be done, the widget calls <b>highlightPlug</b> to retrieve a reference to the plugin.</p>
<p><b>highlightPlug</b> checks wether a plugin is present. Next it will check whether the <b>-rules</b> option has been specified or wether the <b>-rules</b> option has changed. If no rules are specified in <b>-rules</b>, it will look for a pathname in the <b>-rulesdir</b> option. If that is found it will try to load a file called '*.rules', where * is the value of <b>-syntax</b>.</p>
<p>If no plugin is present, or the <b>-syntax</b> option has changed value, <b>highlightPlug</b> loads the plugin. and constructs optionally giving it a reference to the found rules as parameter. if no rules are specified, the plugin will use its internal hardcoded defaults.</p>
<p><b>Changing the rules</b></p>
<p>A set of rules is a list, containing lists of tagnames, followed by options. If you want to see what they look like, you can have a look at the constructors of each plugin module. Every plugin has a fixed set of tagnames it can handle.</p>
<p>There are two ways to change the rules.</p>
<p>You can invoke the <b>rulesEdit</b> method, which is also available through the <b>View</b> menu. The result is a popup in which you can specify color and font options for each tagname. After pressing 'Ok', the edited rules will be applied. If <b>-rulesdir</b> is specified, the rules will be saved on disk as <i>rulesdir/syntax.rules</i>.</p>
<p>You can also use <b>configure</b> to specify a new set of rules. In this you have ofcause more freedom to use all available tag options. For more details about those there is a nice section about tag options in the Tk::Text documentation. After the call to <b>configure</b> it is wise to call <b>highlightPlug</b>.</p>
<p><b>Highlighting text</b></p>
<p>Syntax highlighting is done in a lazy manor. Only that piece of text is highlighted that is needed to present the user a pretty picture. This is done to minimize use of system resources. Highlighting is running on the foreground. Jumping directly to the end of a long fresh loaded textfile may very well take a couple of seconds.</p>
<p>Highlighting is done on a line to line basis. At the end of each line the highlighting status is saved in the list in <b>-colorinf</b>, so when highlighting the next line, the <b>highlight</b> method of <b>CodeText</b> will know how to begin.</p>
<p>The line that needs highlighting is offered to the <b>highlight</b> method of the plugin. This method returns a list of offset and tagname pairs. Take for example the following line of perl code.</p>

<pre> my $mother = 'older than i am';
</pre>
<p>The <b>highlight</b> method of the Perl plugin will return the following list;</p>

<pre> (2 =&gt; 'Reserved',    #'my' is a reserved word
  1 =&gt; 'DEFAULT',     #Space
  7 =&gt; 'Variable',    #$mother
  1 =&gt; 'DEFAULT',     #Space
  1 =&gt; 'Operator',    #'='
  1 =&gt; 'DEFAULT',     #Space
  17 =&gt; 'String',     #'older than i am'
  1 =&gt; 'DEFAULT',)    #;
</pre>
<p>The <b>highlight</b> method of CodeText will then mark positions 0 to 2 as 'Reserved', positions 2 to 3 as 'DEFAULT', positions 3 to 10 as 'Variable', etcetera.</p> <h2>WRITING PLUGINS</h2>
<p>After writing a couple of plugins myself i have come to a couple of guidelines about how to set them up. If you are interested in adding support for your own syntax highlighting problem or language this section is of interest to you.</p>
<p><b>From scratch</b></p>
<p>If you choose to build a plugin completely from scratch, your module needs to meet the following requirements.</p>

<pre> - If you want to write a formal addition to Tk::CodeText, 
   your plugin must be in the namespace 
   Tk::CodeText::YourSyntax.
 - The constructor is called 'new', and it should accept 
   a reference a reference to a list of rules as parameters.
 - The following methods will be called upon by Tk::CodeText: 
     highlight, stateCompare, rules, setSate, 
     getState, syntax.
</pre>
<p>More information about those methods is available in the documentation of Tk::CodeText::None and Tk::CodeText::Template. Good luck, you're on your own now.</p>
<p><b>Inheriting Tk::CodeText::Template</b></p>
<p>For many highlighting problems Tk::CodeText::Template provides a nice basis to start from. Your code could look like this:</p>

<pre> package Tk::CodeText::MySyntax;
 
 use strict;
 use base('Tk::CodeText::Template');
 
 sub new {
    my ($proto, $wdg, $rules) = @_;
    my $class = ref($proto) || $proto;
</pre>
<p>Next, specify the set of hardcoded rules.</p>

<pre>    if (not defined($rules)) {
       $rules =  [
          ['Tagname1', -foreground =&gt; 'red'],
          ['Tagname1', -foreground =&gt; 'red'],
       ];
    };
</pre>
<p>Call the constructor of Tk::CodeText::Template and bless your object.</p>

<pre>    my $self = $class-&gt;SUPER::new($rules);
</pre>
<p>So now we have the SUPER class avalable and we can start defining a couple of things.</p>
<p>You could add a couple of lists, usefull for keywords etc.</p>

<pre>    $self-&gt;lists({
        'Keywords' =&gt; ['foo', 'bar'],
        'Operators' =&gt; ['and', 'or'],
    });
</pre>
<p>For every tag you have to define a corresponding callback like this.</p>

<pre>    $self-&gt;callbacks({
        'Tagname1' =&gt; \&amp;Callback1,
        'Tagname2' =&gt; \&amp;Callback2,
    });
</pre>
<p>You have to define a default tagname like this:</p>

<pre>    $self-&gt;stackPush('Tagname1');
</pre>
<p>Perhaps do a couple of other things but in the end, wrap up the new method.</p>

<pre>    bless ($self, $class);
    return $self;
 }
</pre>
<p>Then you need define the callbacks that are mentioned in the <b>callbacks</b> hash. When you just start writing your plugin i suggest you make them look like this:</p>

<pre> sub callback1 {
    my ($self $txt) = @_;
    return $self-&gt;parserError($txt); #for debugging your later additions
 }
</pre>
<p>Later you add matching statements inside these callback methods. For instance, if you want <i>callback1</i> to parse spaces it is going to look like this:</p>

<pre> sub callback1 {
    my ($self $txt) = @_;
    if ($text =~ s/^(\s+)//) { #spaces
        $self-&gt;snippetParse($1, 'Tagname1'); #the tagname here is optional
        return $text;
    }
    return $self-&gt;parserError($txt); #for debugging your later additions
 }
</pre>
<p>If <i>callback1</i> is the callback that is called by default, you have to add the mechanism for checking lists to it. Hnce, the code will look like this:</p>

<pre> sub callback1 {
    my ($self $txt) = @_;
    if ($text =~ s/^(\s+)//) { #spaces
        $self-&gt;snippetParse($1, 'Tagname1'); #the tagname here is optional
        return $text;
    }
    if ($text =~ s/^([^$separators]+)//) {      #fetching a bare part
        if ($self-&gt;tokenTest($1, 'Reserved')) {
            $self-&gt;snippetParse($1, 'Reserved');
        } elsif ($self-&gt;tokenTest($1, 'Keyword')) {
            $self-&gt;snippetParse($1, 'Keyword');
        } else { #unrecognized text
            $self-&gt;snippetParse($1);
        }
        return $text
    }
    return $self-&gt;parserError($txt); #for debugging your later additions
 }
</pre>
<p>Have a look at the code of Tk::CodeText::Bash. Things should clear up. And then, last but not least, you need a <b>syntax</b> method.</p>
<p><b>Using another module as basis</b></p>
<p>An example of this approach is the Perl syntax module.</p>
<p>Also with this approach you will have to meet the minimum criteria as set out in the <b>From scratch</b> section.</p> <h2>CONTRIBUTIONS</h2>
<p>If you have written a plugin, i will be happy to include it in the next release of Tk::CodeText. If you send it to me, please have it accompanied with the sample of code that you used for testing.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Hans Jeuken (haje@toneel.demon.nl)</dt> 

</dl> <h2>BUGS</h2>
<p>Unknown. If you find any, please contact the author.</p> <h2>TODO</h2>
<dl> 
<dt>Add additional language modules. I am going to need help on this one.</dt> 
 
<dt>HTML and Xresources plugins need rewriting.</dt> 
 
<dt>The sample files in the test suite should be set up so that conformity with the language specification can actually be verified.</dt> 

</dl> <h2>SEE ALSO</h2>
<dl> 
<dt><b>Tk::Text</b>, <b>Tk::TextUndo</b>, <b>Tk::CodeText::None</b>, <b>Tk::CodeText::Perl</b> <b>Tk::CodeText::HTML</b>, <b>Tk::CodeText::Template</b>, <b>Tk::CodeText::Bash</b></dt> 

</dl>
