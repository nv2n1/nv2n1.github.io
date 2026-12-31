---

title: "urxvt-option-popup(1)"
name: "urxvt-option-popup"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-option-popup/"
description: "option-popup – option menu"
---

<p>option-popup – option menu</p> <h2>DESCRIPTION</h2>
<p>Binds a popup menu to Ctrl-Button2 that lets you toggle (some) options at runtime.</p>
<p>Other extensions can extend this popup menu by pushing a code reference onto &quot;@{ $term-&gt;{option_popup_hook} }&quot;, which gets called whenever the popup is being displayed.</p>
<p>Its sole argument is the popup menu, which can be modified. It should either return nothing or a string, the initial boolean value and a code reference. The string will be used as button text and the code reference will be called when the toggle changes, with the new boolean value as first argument.</p>
<p>The following will add an entry &quot;myoption&quot; that changes &quot;$self-&gt;{myoption}&quot;:</p>

<pre>   push @{ $self-&gt;{term}{option_popup_hook} }, sub {
      (&quot;my option&quot; =&gt; $myoption, sub { $self-&gt;{myoption} = $_[0] })
   };
</pre>
