---

title: "urxvt-selection-popup(1)"
name: "urxvt-selection-popup"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urxvt-selection-popup/"
description: "selection-popup – selection management pop-up"
---

<p>selection-popup – selection management pop-up</p> <h2>DESCRIPTION</h2>
<p>Binds a popup menu to Ctrl-Button3 that lets you paste the X selections and either modify or use the internal selection text in various ways (such as uri unescaping, perl evaluation, web-browser starting etc.), depending on content.</p>
<p>Other extensions can extend this popup menu by pushing a code reference onto &quot;@{ $term-&gt;{selection_popup_hook} }&quot;, which gets called whenever the popup is being displayed.</p>
<p>Its sole argument is the popup menu, which can be modified. The selection is in $_, which can be used to decide whether to add something or not. It should either return nothing or a string and a code reference. The string will be used as button text and the code reference will be called when the button gets activated and should transform $_.</p>
<p>The following will add an entry &quot;a to b&quot; that transforms all &quot;a&quot;s in the selection to &quot;b&quot;s, but only if the selection currently contains any &quot;a&quot;s:</p>

<pre>   push @{ $self-&gt;{term}{selection_popup_hook} }, sub {
      /a/ ? (&quot;a to b&quot; =&gt; sub { s/a/b/g }
          : ()
   };
</pre>
