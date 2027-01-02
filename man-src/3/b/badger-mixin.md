---
title: "Badger::Mixin(3)"
name: "badger-mixin"
section: "3"
letter: "b"
url: "/docs/linux/man/3-badger-mixin/"
description: "Badger::Mixin – base class mixin object"
---

<p>Badger::Mixin – base class mixin object</p> <h2>SYNOPSIS</h2>
<p>The "Badger::Mixin" module is a base class for mixin modules. You can use the Badger::Class module to declare mixins:</p><pre><code>    package Your::Mixin::Module;
    
    use Badger::Class
        mixins =&gt; '$FOO @BAR %BAZ bam';
        
    # some sample data/methods to mixin
    our $FOO = 'Some random text';
    our @BAR = qw( foo bar baz );
    our %BAZ = ( hello =&gt; 'world' );
    sub bam { 'just testing' };</code></pre><p>Behind the scenes this adds "Badger::Mixin" as a base class of "Your::Mixin::Module" and calls the mixins method to declare what symbols can be mixed into another module. You can write this code manually if you prefer:</p><pre><code>    package Your::Mixin::Module;
    
    use base 'Badger::Mixin';
    
    __PACKAGE__-&gt;mixins('$FOO @BAR %BAZ bam');
    
    # sample data/methods as before</code></pre><h2>DESCRIPTION</h2>
<p>The Badger::Mixin module is a base class for mixin modules. Mixins are modules that implement functionality that can be mixed into other modules. This allows you to create modules using composition instead of misuing inheritance.</p>
<p>The easiest way to define a mixin module is via the &quot;Badger::Class&quot; module.</p>

<pre>    package Your::Mixin::Module;
    
    use Badger::Class
        mixins =&gt; '$FOO @BAR %BAZ bam';
</pre>
<p>This is syntactic sugar for the following code:</p>

<pre>    package Your::Mixin::Module;
    
    use base 'Badger::Mixin';
    __PACKAGE__-&gt;mixins('$FOO @BAR %BAZ bam');
</pre>
<p>The mixin module declares what symbols it makes available for mixing using the <b>mixins()</b> (plural) method (either indirectly as in the first example, or directly as in the second).</p>
<p>The <b>mixin()</b> (singular) method can then be used to mix those symbols into another module. Badger::Class provides the mixin hook which you can use:</p>

<pre>    package Your::Other::Module;
    
    use Badger::Class
        mixin =&gt; 'Your::Mixin::Module';
</pre>
<p>Or you can call the <b>mixin()</b> method manually if you prefer.</p>

<pre>    package Your::Other::Module;
    
    use Your::Mixin::Module;
    Your::Mixin::Module-&gt;mixin(__PACKAGE__);
</pre>
<p>Mixins are little more than modules with a specialised export mechanism. In fact, the &quot;Badger::Mixin&quot; module uses the Badger::Exporter behind the scenes to export the mixin symbols into the target package. Mixins are intentionally simple. If you want to do anything more complicated in terms of exporting symbols then you should use the Badger::Exporter module directly instead.</p> <h2>METHODS</h2> <h3>mixins($symbols)</h3>
<p>This method is used to declare what symbols are available for mixing in to other packages. Symbols can be specified as a list of items, a reference to a list of items or as a single whitespace delimited string.</p>

<pre>    package Your::Module;
    use base 'Badger::Mixin';
    
    # either list of symbols...
    __PACKAGE__-&gt;mixins('$FOO', '@BAR', '%BAZ', 'bam');
    
    # ...or reference to a list
    __PACKAGE__-&gt;mixins(['$FOO', '@BAR', '%BAZ', 'bam']);
    
    # ...or single string of whitespace delimited symbols
    __PACKAGE__-&gt;mixins('$FOO @BAR %BAZ bam');
</pre> <h3>mixin($package)</h3>
<p>This method is used to mixin the symbols declared via <b>mixins()</b> into the package specified by the $package argument.</p>

<pre>    Your::Mixin::Module-&gt;mixin('My::Module');
</pre> <h2>AUTHOR</h2>
<p>Andy Wardley &lt;http://wardley.org/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2005-2009 Andy Wardley. All rights reserved.</p> <h2>SEE ALSO</h2>
<p>Badger::Class</p>
