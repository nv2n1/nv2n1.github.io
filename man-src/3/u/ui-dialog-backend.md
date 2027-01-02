---
title: "UI::Dialog::Backend(3)"
name: "ui-dialog-backend"
section: "3"
letter: "u"
url: "/docs/linux/man/3-ui-dialog-backend/"
description: "UI::Dialog::Backend – simply a collection of primarily internal methods."
---

<p>UI::Dialog::Backend – simply a collection of primarily internal methods.</p> <h2>SYNOPSIS</h2>
<pre><code>  use UI::Dialog::Backend;
  BEGIN {
    use vars qw( @ISA );
    @ISA = qw( UI::Dialog::Backend );
  }</code></pre><h2>ABSTRACT</h2>
<p>UI::Dialog::Backend is simply a collection of primarily internal methods.</p> <h2>DESCRIPTION</h2>
<p>While this module is inherited by all UI::Dialog backend modules, this module itself is not meant for direct usage. The &quot;STATE METHODS&quot; and &quot;UTILITY METHODS&quot; documentation is applicable to all backends thus rendering the POD for this class more important to the end-programmer than the usage of the class itself.</p> <h2>EXPORT</h2>
<p>None</p> <h2>INHERITS</h2>
<p>None</p> <h2>BACKEND EXTENSIONS</h2> <h3>nautilus</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @paths = $d-&gt;nautilus-&gt;paths();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method gives access to the UI::Dialog::Backend::Nautilus class. This will automagically try to load the UI::Dialog::Backend::Nautilus module or it will silently fail.</p>  <h3>xosd</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;xosd-&gt;line( &quot;a line of text on your screen&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method gives access to the UI::Dialog::Backend::XOSD class. This will automagically try to load the UI::Dialog::Backend::XOSD module or it will silently fail.</p>  <h3>notify_send</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;notify_send-&gt;notify_send( &quot;a line of text on your screen&quot; );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method gives access to the UI::Dialog::Backend::NotifySend class. This will automagically try to load the UI::Dialog::Backend::NotifySend module or it will silently fail.</p>  <h2>STATE METHODS</h2> <h3>attr( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $value = $self-&gt;attr('listheight');
 my $new_value = $d-&gt;attr('listheight',5);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Either sets and returns the value of the desired attribute, or just returns the value of the desired attribute.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a single SCALAR.</p>  <h3>state( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> if ($d-&gt;state() eq &quot;OK&quot;) {
   # the last user response was &quot;OK&quot;
 } else {
   # something other than an &quot;OK&quot; response
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the state of the last dialog widget command. The value can be one of &quot;OK&quot;, &quot;CANCEL&quot; or &quot;ESC&quot;. The return data is based on the exit codes (return value) of the last widget displayed. Some backends also support other exit values than the standard few and these are represented as &quot;EXTRA&quot; (3), &quot;HELP&quot; (2), and &quot;ERROR&quot; (255).</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a single SCALAR.</p>  <h3>ra( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @array = $d-&gt;ra();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the last widget's data as an array.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY.</p>  <h3>rs( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;rs();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the last widget's data as a (possibly multiline) string.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR.</p>  <h3>rv( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $string = $d-&gt;rv();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Returns the last widget's exit status, aka: return value. This is the value used when determining the <b>state()</b> of a widget.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR.</p>  <h2>CALLBACK FUNCTIONS</h2> <h3>PRE</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_PRE {
   my $widget_args = shift();
   print &quot;Caller: &quot;.$args-&gt;{'caller'}.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { PRE =&gt; \&amp;CB_PRE } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and is called before any widget performs any operations.</p>  <h3>POST</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_POST {
   my $widget_args = shift();
   my $state = shift();
   print &quot;Caller: &quot;.$args-&gt;{'caller'}.&quot;, State: &quot;.$state.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { POST =&gt; \&amp;CB_POST } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and the one word state indicator (as reported by <b>state()</b>) and is called after all widget operations have been performed (including other callback functions).</p>  <h3>OK</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_OK_FUNC {
   my $widget_args = shift();
   print &quot;Widget caller: &quot;.$args-&gt;{'caller'}.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { OK =&gt; \&amp;CB_OK_FUNC } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and is called when any widget finishes with a <b>state()</b> of &quot;OK&quot; but before the POST callback.</p>  <h3>CANCEL</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_CANCEL {
   my $widget_args = shift();
   print &quot;Caller: &quot;.$args-&gt;{'caller'}.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { CANCEL =&gt; \&amp;CB_CANCEL } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and is called when any widget finishes with a <b>state()</b> of &quot;CANCEL&quot; but before the POST callback. Be forewarned that with respect to the <b>yesno()</b> type widgets, a user response of &quot;NO&quot; is interpreted as &quot;CANCEL&quot; and will execute this function.</p>  <h3>ESC</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_ESC {
   my $widget_args = shift();
   print &quot;Caller: &quot;.$args-&gt;{'caller'}.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { ESC =&gt; \&amp;CB_ESC } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and is called when any widget finishes with a <b>state()</b> of &quot;ESC&quot; but before the POST callback.</p>  <h3>HELP</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_HELP {
   my $widget_args = shift();
   print &quot;Caller: &quot;.$args-&gt;{'caller'}.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { HELP =&gt; \&amp;CB_HELP } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and is called when any widget finishes with a <b>state()</b> of &quot;HELP&quot; but before the POST callback. The user response of &quot;HELP&quot; is not supported by all backends.</p>  <h3>EXTRA</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> sub CB_EXTRA {
   my $widget_args = shift();
   print &quot;Caller: &quot;.$args-&gt;{'caller'}.&quot;\n&quot;;
 }
 my $d = new UI::Dialog ( callbacks =&gt; { EXTRA =&gt; \&amp;CB_EXTRA } );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This function recieves a hasref of the current argument values and is called when any widget finishes with a <b>state()</b> of &quot;EXTRA&quot; but before the POST callback. The user response of &quot;EXTRA&quot; is not supported by all backends.</p>  <h2>UTILITY METHODS</h2> <h3>beep( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;beep();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>If the <b><a href="/docs/linux/man/1-beep/">beep</a></b>(1) application can be found, use it to make a beep sound. Otherwise print &quot;\a&quot; to STDERR which normally is good enough to make some noise.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) regardless of result.</p>  <h3>clear( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $d-&gt;clear();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Clear the terminal screen via STDOUT and the `clear` command. This method is technically useless for any GUI based dialog variants.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) regardless of result.</p>  <h3>word_wrap( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my @wrapped_text = $d-&gt;word_wrap($cols,$indent,$sub_indent,@text);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Using the Text::Wrap::wrap function, wrap the words in a string (or array of strings). This is primarily used within the <b>_organize_text()</b> method but may be of use to the end-programmer.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A word-wrapped version of the given text data.</p>  <h3>gen_tempfile_name( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $tempfile = $d-&gt;gen_tempfile_name();
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method returns a temporary file name generated using one of the following (in order): the File::Temp perl module if detected, the program &quot;mktemp&quot; or an extremely simplistic built-in name generator.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A temporary file name.</p>  <h3>gen_random_string( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $random_string = $d-&gt;gen_random_string(5);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will return a string of random (printable) characters of an arbitrary user-definable length (defaults to 5);</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>A string of random ASCII characters.</p>  <h2>WIDGET WRAPPER METHODS</h2>
<p>These methods are common methods to most backends as they do not have native support for the functionality, yet the functionality is achievable by utilizing existing compatible methods.</p> <h3>fselect( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $path = $self-&gt;fselect( path =&gt; $start_path );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Using the <b>menu()</b> and <b>msgbox()</b> widgets we can simulate a file browser interface. Note: to select a directory, go into it and then pick the '.' entry.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR for positive results and FALSE (0) for everything else.</p>  <h3>dselect( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $path = $self-&gt;dselect( path =&gt; $start_path );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Using the <b>fselect()</b> widget we can simulate a directory browser interface. Note: to select a directory, go into it and then pick the '.' entry.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR for positive results and FALSE (0) for everything else.</p>  <h2>BACKEND METHODS</h2>
<p>These methods are only necessary for someone wishing to create more UI::Dialog::Backend:: Modules. These are never needed to be directly used but are none the less documented here for reference purposes.</p> <h3>command_state( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> if ($self-&gt;command_state(&quot;/some/shell/command&quot;)) {
   #: command succeeded
 } else {
   #: command failed
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will execute the given command and send STDOUT and STDERR to /dev/null then analyse the exit code and return accordingly.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for positive results and FALSE (0) for anything else.</p>  <h3>command_string( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my ($rv,$scalar) = $self-&gt;command_string(&quot;/some/shell/command&quot;);
 if ($rv &gt;= 1) {
   #: command failed
 } else {
   #: command succeeded
   print &quot;The command results: &quot;.$scalar.&quot;\n&quot;;
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will execute the given command, catch STDOUT and STDERR, then return the SCALAR data.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR for positive results and FALSE (0) for anything else.</p>  <h3>command_array( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my ($rv,@array) = $self-&gt;command_array(&quot;/some/shell/command&quot;);
 if ($rv &gt;= 1) {
   #: command failed
 } else {
   #: command succeeded
   foreach my $line_of_output (@array) {
      print &quot;The command results: &quot;.$line_of_output.&quot;\n&quot;;
   }
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will execute the given command, catch STDOUT and STDERR, then return the data, split by newlines, as an ARRAY.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAY for positive results and FALSE (0) for anything else.</p>  <h3>_pre( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $args = $self-&gt;_pre(@_);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will use <b>_merge_attrs()</b>, perform any pre-widget-exec things and then return the current argument list as a hashref. This is used in every widget before anything is actually done in the widget and is responsible for running the optional callback function labelled &quot;PRE&quot;.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a HASHREF.</p>  <h3>_post( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $self-&gt;_post( $args );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method is used in every widget after all operations (for the immediate widget call) are complete but before the widget actually returns anything. This method is responsible for running the optional callback funcions labelled &quot;OK&quot;, &quot;ESC&quot;, &quot;CANCEL&quot; and &quot;POST&quot; with &quot;POST&quot; being executed absolutely last.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>Nothing.</p>  <h3>_merge_attrs( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $args = $self-&gt;_merge_attrs(@_);
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will apply the arguments passed in with the defaults stored in $self-&gt;{'_opts'} (which was instantiated upon object construction). The return result is the &quot;current&quot; options as defined by the defaults with the argument options overriding them.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a HASHREF.</p>  <h3>_find_bin( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $ZenityBinaryPath = $self-&gt;_find_bin('zenity');
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will look in the default path directories for the program of the given name. The default PATH list is: /bin, /usr/bin, /usr/local/bin, /opt/bin.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR.</p>  <h3>_esc_text( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $escaped_text = $self-&gt;_esc_text( $raw_text );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will escape the following with a prefixing '\' character:</p>
<pre>  Character -&gt; Escaped
      &quot;          \&quot;
      `          \`
      (          \(
      )          \)
      [          \[
      ]          \]
      {          \}
      }          \}
      $          \$
      &lt;          \&lt;
      &gt;          \&gt;
</pre> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an SCALAR for positive results and FALSE (0) for anything else.</p>  <h3>_strip_text( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $clean_text = $self-&gt;_strip_text( $text_with_markup );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will strip various markup sequences from within the given argument data.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an SCALAR for positive results and FALSE (0) for anything else.</p>  <h3>_organize_text( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $final_text1 = $self-&gt;_organize_text( $text_with_markup );
 my $final_text2 = $self-&gt;_organize_text( \@text_with_markup );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This will strip various markup sequences from within the given argument data.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>a SCALAR for positive results and FALSE (0) for anything else.</p>  <h3>_is_bsd( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> if ($self-&gt;_is_bsd()) {
   # do something with BSD specific characteristics
 } else {
   # do something with general perl characteristics
 }
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This simply checks (case-insensitively) the perlvar $^0 for the string &quot;bsd&quot;.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for positive results and FALSE (0) for anything else.</p>  <h3>_list_dir( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> my $menu_list = $self-&gt;_list_dir( '/some/path/to/a/directory',
                                   [ 'optional', 'prefix', 'items' ] );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>Gather a list of the contents of a directory and forumlate a list suitable for use with most (if not all) file/path selection dialog variant widgets. An optional array reference will have all elements prefixing the directory list.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>an ARRAYREF for positive results and FALSE (0) for anything else.</p>  <h3>_debug( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $self-&gt;_debug( $debuging_message_string, $debuging_level );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method will print to STDERR the debugging message provided if and only if the debuging level is greater than or equal to the $debuging_level. The debugging level argument is optional and defaults to a level of 1.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for positive results and FALSE (0) for anything else.</p>  <h3>_error( )</h3>
<dl> 
<dt>EXAMPLE</dt> 

</dl> <pre> $self-&gt;_error( $error_message_string );
</pre> 
<dl> 
<dt>DESCRIPTION</dt> 

</dl> <p>This method will print to STDERR the error message provided regardless of debugging level.</p> 
<dl> 
<dt>RETURNS</dt> 

</dl> <p>TRUE (1) for positive results and FALSE (0) for anything else.</p>  <h2>SEE ALSO</h2>
<dl> 
<dt>PERLDOC</dt> 
<dd> <pre> UI::Dialog
 UI::Dialog::Console
 UI::Dialog::GNOME
 UI::Dialog::KDE
 UI::Dialog::Backend::ASCII
 UI::Dialog::Backend::CDialog
 UI::Dialog::Backend::GDialog
 UI::Dialog::Backend::KDialog
 UI::Dialog::Backend::Nautilus
 UI::Dialog::Backend::Whiptail
 UI::Dialog::Backend::XDialog
 UI::Dialog::Backend::XOSD
 UI::Dialog::Backend::Zenity
    </pre> </dd> 
<dt>MAN FILES</dt> 
<dd> <pre> dialog(1), whiptail(1), zenity(1), gdialog(1), Xdialog(1),
 kdialog(1), nautilus(1) and osd_cat(1).
    </pre> </dd>
</dl> <h2>BUGS</h2>
<p>Please email the author with any bug reports. Include the name of the module in the subject line.</p> <h2>AUTHOR</h2>
<p>Kevin C. Krinke, &lt;kevin@krinke.ca&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2004-2016  Kevin C. Krinke &lt;kevin@krinke.ca&gt;
 This library is free software; you can redistribute it and/or
 modify it under the terms of the GNU Lesser General Public
 License as published by the Free Software Foundation; either
 version 2.1 of the License, or (at your option) any later version.
 This library is distributed in the hope that it will be useful,
 but WITHOUT ANY WARRANTY; without even the implied warranty of
 MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the GNU
 Lesser General Public License for more details.
 You should have received a copy of the GNU Lesser General Public
 License along with this library; if not, write to the Free Software
 Foundation, Inc., 59 Temple Place, Suite 330, Boston, MA  02111-1307 USA
</pre>
