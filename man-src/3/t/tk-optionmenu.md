---
title: "Tk::Optionmenu(3)"
name: "tk-optionmenu"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-optionmenu/"
description: "Tk::Optionmenu – Let the user select one of some predefined options values"
---

<p>Tk::Optionmenu – Let the user select one of some predefined options values</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Optionmenu;
    $opt = $w-&gt;Optionmenu(
                        -options =&gt; REFERENCE_to_OPTIONLIST,
                        -command =&gt; CALLBACK,
                        -variable =&gt; SCALAR_REF,
                        );
    $opt-&gt;addOptions( OPTIONLIST );
    # OPTION LIST is
    #   a)  $val1, $val2, $val3,...
    #   b)  [ $lab1=&gt;$val1], [$lab2=&gt;val2], ... ]
    #   c)  combination of a) and b), e.g.,
    #       val1, [$lab2=&gt;val2], val3, val4, [...], ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Optionmenu</b> widget allows the user chose between a given set of options.</p>
<p>If the user should be able to change the available option have a look at Tk::BrowseEntry.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-options</dt> 
<dd>(Re)sets the list of options presented.</dd> 
<dt>-command</dt> 
<dd>Defines the callback that is invokes when a new option is selected.</dd> 
<dt>-variable</dt> 
<dd>Reference to a scalar that contains the current value of the selected option.</dd> 
<dt>-textvariable</dt> 
<dd>Reference to a scalar that contains the text label of the current value of the selected option.</dd>
</dl> <h2>METHODS</h2>
<dl> 
<dt>addOptions</dt> 
<dd>Adds OPTION_LIST to the already available options.</dd>
</dl> <h2>EXAMPLE</h2>
<pre> use Tk;
 my $mw = MainWindow-&gt;new();
 my ($var, $tvar);
 my $opt = $mw-&gt;Optionmenu(
        -options =&gt; [[jan=&gt;1], [feb=&gt;2], [mar=&gt;3], [apr=&gt;4]],
        -command =&gt; sub { print &quot;got: &quot;, shift, &quot;\n&quot; },
        -variable =&gt; \$var,
        -textvariable =&gt; \$tvar
       )-&gt;pack;
 $opt-&gt;addOptions([may=&gt;5],[jun=&gt;6],[jul=&gt;7],[aug=&gt;8]);
 my $f = $mw-&gt;Frame(-relief=&gt;'groove', -borderwidth =&gt; 2)-&gt;pack;
 $f-&gt;Label(-textvariable=&gt;\$tvar)-&gt;pack(-side =&gt; 'left');
 $f-&gt;Label(-text =&gt; &quot; -&gt; &quot;)-&gt;pack(-side =&gt; 'left');
 $f-&gt;Label(-textvariable=&gt;\$var)-&gt;pack(-side =&gt; 'left');
 $mw-&gt;Button(-text=&gt;'Exit', -command=&gt;sub{$mw-&gt;destroy})-&gt;pack;
 MainLoop;
</pre> <h2>SEE ALSO</h2>
<p>Tk::Menubutton, Tk::BrowseEntry</p>
