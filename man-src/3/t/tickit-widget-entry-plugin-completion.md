---
title: "Tickit::Widget::Entry::Plugin::Completion(3)"
name: "tickit-widget-entry-plugin-completion"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tickit-widget-entry-plugin-completion/"
description: "\"Tickit::Widget::Entry::Plugin::Completion\" – add word-completion logic to a Tickit::Widget::Entry"
---

<p>&quot;Tickit::Widget::Entry::Plugin::Completion&quot; – add word-completion logic to a Tickit::Widget::Entry</p> <h2>SYNOPSIS</h2>
<pre><code>   use Tickit::Widget::Entry;
   use Tickit::Widget::Entry::Plugin::Completion;
   my $entry = Tickit::Widget::Entry-&gt;new( ... );
   Tickit::Widget::Entry::Plugin::Completion-&gt;apply( $entry,
      words =&gt; [ make_words() ],
   );
   ...</code></pre><h2>DESCRIPTION</h2>
<p>This package applies code to a Tickit::Widget::Entry instance to implement word-completion logic while editing. This logic is activated by pressing the &quot;&lt;Tab&gt;&quot; key.</p>
<p>If the word currently being edited has a unique match in the list of words, then the word is completed entirely, followed by a space.</p>
<p>If there are multiple words that could complete from the word at the cursor, then a popup menu is presented showing the next available characters or matches. The user can continue typing more characters to narrow down the choice until a unique match is found.</p> <h2>METHODS</h2> <h3>apply</h3>
<pre>   Tickit::Widget::Entry::Plugin::Completion-&gt;apply( $entry, %params )
</pre>
<p>Applies the plugin code to the given Tickit::Widget::Entry instance.</p>
<p>The following named parameters are recognised</p>
<dl> 
<dt>gen_words =&gt; CODE</dt> 
<dd> <pre>   @words = $gen_words-&gt;( %args )
    </pre> <p>A CODE reference to a subroutine used to generate the list of words at the current position. It is passed the following name/value pairs to assist it:</p> </dd>
</dl> <dl> 
<dt>word =&gt; STRING</dt> 
<dd>The partial word currently being completed.</dd> 
<dt>wordpos =&gt; INT</dt> 
<dd>The position of the beginning of the word, within the line. Will be 0 for the initial word of the line.</dd> 
<dt>entry =&gt; &quot;Tickit::Widget::Entry&quot;</dt> 
<dd>The underlying entry widget instance.</dd>
</dl> 
<dl> 
<dt>words =&gt; ARRAY</dt> 
<dd>A shortcut to providing &quot;gen_words&quot;; a reference to an array containing all the possible words, in no particular order, that are offered for completion.</dd> 
<dt>use_popup =&gt; BOOL</dt> 
<dd>Optional. If false, do not display a popup menu. Defaults to true. <p>When this is disabled, the completion logic will apply longest-prefix matching on the set of available words, but will not otherwise display or offer any interactive UI on the list of matches.</p> </dd> 
<dt>ignore_case =&gt; BOOL</dt> 
<dd>Optional. If true, word matching will be performed ignoring case, by using the &quot;/i&quot; regexp flag. Defaults to false. When the completion logic has selected a word to insert, it may change the case of the text already in the buffer to match the completion word.</dd> 
<dt>append_after_word =&gt; STRING</dt> 
<dd>Optional. If set, append this string after a successful unique match. Defaults to a single space.</dd>
</dl> <h2>AUTHOR</h2>
<p>Paul Evans &lt;leonerd@leonerd.org.uk&gt;</p>
