---
title: "Tk::Menu::Item(3)"
name: "tk-menu-item"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-menu-item/"
description: "Tk::Menu::Item – Base class for Menu items"
---

<p>Tk::Menu::Item – Base class for Menu items</p> <h2>SYNOPSIS</h2>
<pre><code>   require Tk::Menu::Item;
   my $but = $menu-&gt;Button(...);
   $but-&gt;configure(...);
   my $what = $but-&gt;cget();
   package Whatever;
   require Tk::Menu::Item;
   @ISA = qw(Tk::Menu::Item);
   sub PreInit
   {
    my ($class,$menu,$info) = @_;
    $info-&gt;{'-xxxxx'} = ...
    my $y = delete $info-&gt;{'-yyyy'};
   }</code></pre><h2>DESCRIPTION</h2>
<p>Tk::Menu::Item is the base class from which Tk::Menu::Button, Tk::Menu::Cascade, Tk::Menu::Radiobutton and Tk::Menu::Checkbutton are derived. There is also a Tk::Menu::Separator.</p>
<p>Constructors are declared so that $menu-&gt;Button(...) etc. do what you would expect.</p>
<p>The &quot;-label&quot; option is pre-processed allowing ~ to be prefixed to the character to derive a &quot;-underline&quot; value. Thus</p>

<pre>    $menu-&gt;Button(-label =&gt; 'Goto ~Home',...)
    is equivalent to
    $menu-&gt;Button(-label =&gt; 'Goto Home', -underline =&gt; 6, ...)
</pre>
<p>The &quot;Cascade&quot; menu item creates a sub-menu and accepts these options:</p>
<dl> 
<dt><b>-menuitems</b></dt> 
<dd>A list of items for the sub-menu. Within this list (which is also accepted by Menu and Menubutton) the first two elements of each item should be the &quot;constructor&quot; name and the label:  <pre>    -menuitems =&gt; [
                   [Button      =&gt; '~Quit', -command =&gt; [destroy =&gt; $mw]],
                   [Checkbutton =&gt; '~Oil',  -variable =&gt; \$oil],
                  ]
    </pre> </dd> 
<dt><b>-postcommand</b></dt> 
<dd>A callback to be invoked before posting the menu.</dd> 
<dt><b>-tearoff</b></dt> 
<dd>Specifies whether sub-menu can be torn-off or not.</dd> 
<dt><b>-menuvar</b></dt> 
<dd>Scalar reference that will be set to the newly-created sub-menu.</dd>
</dl>
<p>The returned object is currently a blessed reference to an array of two items: the containing Menu and the 'label'. Methods &quot;configure&quot; and &quot;cget&quot; are mapped onto underlying &quot;entryconfigure&quot; and &quot;entrycget&quot;.</p>
<p>The main purpose of the OO interface is to allow derived item classes to be defined which pre-set the options used to create a more basic item.</p> <h2>BUGS</h2>
<p>This OO interface is very new. Using the label as the &quot;key&quot; is a problem for separaror items which don't have one. The alternative would be to use an index into the menu but that is a problem if items are deleted (or inserted other than at the end).</p>
<p>There should probably be a PostInit entry point too, or a more widget like defered 'configure'.</p>
