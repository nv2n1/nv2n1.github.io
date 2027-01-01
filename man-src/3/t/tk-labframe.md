---
title: "Tk::LabFrame(3)"
name: "tk-labframe"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-labframe/"
description: "Tk::LabFrame – labeled frame."
---

<p>Tk::LabFrame – labeled frame.</p> <h2>SYNOPSIS</h2>
<pre><code>use Tk::LabFrame;
$f = $parent-&gt;LabFrame(?-label=&gt;text, -labelside=&gt;where, ...?);</code></pre><h2>DESCRIPTION</h2>
<p><b>LabFrame</b> is exactly like <b>Frame</b> and additionally allows one to add a label to the frame.</p> <h2>WIDGET-OPTIONS</h2>
<p><b>LabFrame</b> supports the same options as the Frame widget.</p>
<p>Additional options of <b>LabFrame</b> are:</p>
<dl> 
<dt><b>-font</b> =&gt; <i>font</i></dt> 
<dd>Specifies the label's font</dd> 
<dt><b>-foreground</b> =&gt; <i>color</i></dt> 
<dd>Specifies the label's foreground color</dd> 
<dt><b>-label</b> =&gt; <i>text</i></dt> 
<dd>The text of the label to be placed with the Frame.</dd> 
<dt><b>-labelside</b> =&gt; <i>where</i></dt> 
<dd><i>Where</i> can be one of <b>left</b>, <b>right</b>, <b>top</b>, <b>bottom</b> or <b>acrosstop</b>. The first four work as might be expected and place the label to the left, right, above or below the frame respectively. The <b>acrosstop</b> creates a grooved frame around the central frame and puts the label near the northwest corner such that it appears to &quot;overwrite&quot; the groove.</dd> 
<dt><b>-labelvariable</b> =&gt; <i>scalar_ref</i></dt> 
<dd>Specifies a reference to a variable and used as an alternative to -label. If the value of the variable changes, then the widget will be updated automatically to reflect the change. Used like -textvariable.</dd>
</dl> <h2>ADVERTISED SUBWIDGETS</h2>
<p>See &quot;Subwidget&quot; in Tk::mega how to use advertised widgets.</p>
<dl> 
<dt><i>border</i></dt> 
<dd> <pre>  Frame used to display the border
    </pre> </dd> 
<dt><i>frame</i></dt> 
<dd> <pre>  Frame used to create new LabFrame children.
    </pre> </dd> 
<dt><i>label</i></dt> 
<dd> <pre>  Label used for displaying text
    </pre> </dd>
</dl> <h2>EXAMPLE</h2>
<p>Run the following test program to see this in action:</p>

<pre>    use strict;
    use Tk;
    require Tk::LabFrame;
    require Tk::LabEntry;
    my $test = 'Test this';
    my $mw = Tk::MainWindow-&gt;new;
    my $f = $mw-&gt;LabFrame(-label =&gt; &quot;This is a label&quot;,
                           -labelside =&gt; &quot;acrosstop&quot;);
    $f-&gt;LabEntry(-label =&gt; &quot;Testing&quot;, -textvariable =&gt; \$test)-&gt;pack;
    $f-&gt;pack;
    Tk::MainLoop;
</pre> <h2>BUGS</h2>
<p>Perhaps <b>LabFrame</b> should be subsumed within the generic pTk labeled widget mechanism.</p> <h2>AUTHOR</h2>
<p><b>Rajappa Iyer</b> rsi@earthling.net</p>
<p>This code is derived from LabFrame.tcl and LabWidg.tcl in the Tix4.0 distribution by Ioi Lam. The code may be redistributed under the same terms as Perl.</p>
