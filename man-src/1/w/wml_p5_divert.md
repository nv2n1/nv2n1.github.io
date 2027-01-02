---
title: "wml_p5_divert(1)"
name: "wml_p5_divert"
section: "1"
letter: "w"
url: "/docs/linux/man/1-wml_p5_divert/"
description: "Divert – Text Diversion Filter"
---

<p>Divert – Text Diversion Filter</p> <h2>SYNOPSIS</h2>
<pre><code>divert [-o outputfile] [-q] [-v] [inputfile]</code></pre><h2>DESCRIPTION</h2>
<p>The <i>divert</i> program reads <i>inputfile</i> or from &quot;stdin&quot; and applies a 2-pass diversion filter to its contents. In pass 1 all diversion locations are accumulated and in pass 2 these locations are recursively expanded at their dump positions. The diversion filter is controlled by directives found in the input data:</p>
<dl> 
<dt><b>{#</b><i>NAME</i><b>#}</b> (or <b>&lt;&lt;</b><i>NAME</i><b>&gt;&gt;</b>)</dt> 
<dd>This defines the dump position of the location <i>NAME</i>. All accumulated data which <i>finally</i> has to been diverted to <i>NAME</i> is inserted at this data position. Notice: the final data of a location <i>NAME</i> has not to be known at this point, because the expansion of such location dumps are done in pass 2. You can also dump a location more than once, but the contents is always the same, independent of the data position where the location dump tag stays. The <i>NAME</i> can be any symbolic name matching &quot;[a-zA-Z][a-zA-Z0-9_]*&quot;.</dd> 
<dt><b>{#</b>[<b>!</b>]<i>NAME</i>[<b>!</b>]<b>#:</b> (or <b>..</b>[<b>!</b>]<i>NAME</i>[<b>!</b>]<b>&gt;&gt;</b>)</dt> 
<dd>This enters the location <i>NAME</i> (or <i>diverts</i> the data flow to it, hence the name for this filter). In other words: the data flow now goes on at location <i>NAME</i>. All following data (up to end of file or the next location leave tag) gets appended to location <i>NAME</i>. You can nest diversions by entering other locations at any point, because the locations are remembered on a stack. The default entered location is named ``&quot;main&quot;''. The top most location is named ``&quot;null&quot;'' which neither can be entered nor leaved explicitly. But of course the ``&quot;null&quot;'' diversion can be manually dumped, for instance when using it for error messages. <p>There are two special features for diverting data which are controlled by the &quot;&quot;!&quot;&quot; characters preceding or following the <i>NAME</i> identifier:</p> </dd>
</dl> <dl> 
<dt><b>!</b><i>NAME</i></dt> 
<dd>This sets the data flow position to the <i>begin</i> of location <i>NAME</i>, i.e. it actually discards the current (already diverted) contents of location <i>NAME</i> before entering it. Use this to overwrite a locations contents.</dd> 
<dt><i>NAME</i><b>!</b></dt> 
<dd>This marks this location entry as <i>overwritable</i>, i.e. it enters location <i>NAME</i> but when the corresponding leave tag is found, the data-flow position for <i>NAME</i> gets automatically reset to its begin. Use this if you want to set the default contents for a location which only gets used if no other diversions occur to it (because any following diversions to this location will be overwrite the contents). This feature is usually used for a template scheme.</dd> 
<dt><b>!</b><i>NAME</i><b>!</b></dt> 
<dd>Just the combination of the above two features. Use this to both discard the current contents of location <i>NAME</i> and set a new default for it.</dd>
</dl> 
<dl> 
<dt><b>:#</b>[<i>NAME</i>]<b>#}</b> (or <b>&lt;&lt;</b>[<i>NAME</i>]<b>..</b>)</dt> 
<dd>This leaves the current location, i.e. enters again the location which was active when this location was entered. There is no need to leave all locations at the end of the input data. All still entered locations are automatically left at end of file because this is essential for a template scheme.</dd>
</dl>
<p>Notice that there are two ways of using (and thinking) about the filtering mechanism this program provides:</p>
<dl> 
<dt><b>Macro Mechanism</b></dt> 
<dd>This is the &quot;predefined&quot; way of thinking here. Use it like this:  <pre>  FOO
  {#BAR#}
  QUUX
  {#BAR#:
  BAZ
  :##}
    </pre> <p>Here you are thinking of the mechanism as a macro mechanism where you <i>expand</i> a macro at one data position while you define it via <i>begin</i> and <i>end</i> tags.</p> </dd> 
<dt><b>Diversion Mechanism</b></dt> 
<dd>This is the alternative way of thinking. Use it like this:  <pre>  FOO
  &lt;&lt;BAR&gt;&gt;
  QUUX
  ..BAR&gt;&gt;
  BAZ
  &lt;&lt;..
    </pre> <p>In other words: You are thinking of the mechanism as a diversion mechanism where you <i>dump</i> a location at one data position while you divert to it by <i>entering</i> end <i>leaving</i> the location (here <b>BAR</b>) at other positions.</p> </dd>
</dl>
<p>You can even intermix both ways because both are just alternative syntax variants which are treated the same.</p> <h2>EXAMPLE</h2>
<pre>  {#HEAD#}
  {#BODY#}
  {#FOOT#}
  {#FOOT#:
  Quux
  :##}
  {#BODY#:
  Bar
  :##}
  {#HEAD#:
  Foo
  :##}
</pre> <h2>OPTIONS</h2>
<dl> 
<dt><b>-o</b> <i>outputfile</i></dt> 
<dd>This redirects the output to <i>outputfile</i>. Usually the output will be send to <i>stdout</i> if no such option is specified or <i>outputfile</i> is ``&quot;-&quot;''.</dd> 
<dt><b>-q</b></dt> 
<dd>This sets quiet mode where warnings are suppressed.</dd> 
<dt><b>-v</b></dt> 
<dd>This sets verbose mode where some processing information will be given on <i>stderr</i>.</dd>
</dl> <h2>AUTHORS</h2>
<pre> Ralf S. Engelschall
 rse@engelschall.com
 www.engelschall.com
 Denis Barbier
 barbier@engelschall.com
</pre>
