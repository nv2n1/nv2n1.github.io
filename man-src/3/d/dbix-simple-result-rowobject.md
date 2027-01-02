---
title: "DBIx::Simple::Result::RowObject(3)"
name: "dbix-simple-result-rowobject"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dbix-simple-result-rowobject/"
description: "DBIx::Simple::Result::RowObject – Simple result row object class"
---

<p>DBIx::Simple::Result::RowObject – Simple result row object class</p> <h2>DESCRIPTION</h2>
<p>This class is the default for the &quot;object&quot; and &quot;objects&quot; result object methods. Mainly, it provides syntactic sugar at the expense of performance.</p>
<p>Instead of writing</p>

<pre>    my $r = $db-&gt;query('SELECT foo, bar FROM baz')-&gt;hash;
    do_something_with $r-&gt;{foo}, $r-&gt;{bar};
</pre>
<p>you may write</p>

<pre>    my $r = $db-&gt;query('SELECT foo, bar FROM baz')-&gt;object;
    do_something_with $r-&gt;foo, $r-&gt;bar;
</pre>
<p>This class is a subclass of Object::Accessor, which provides per-object (rather than per-class) accessors. Your records must not have columns names like these:</p>

<pre>    * can
    * ls_accessors
    * ls_allow
    * mk_accessor
    * mk_clone
    * mk_flush
    * mk_verify
    * new
    * register_callback
    * ___autoload
    * ___callback
    * ___debug
    * ___error
    * ___get
    * ___set
</pre>
<p>And of course DESTROY and AUTOLOAD, and anything that new versions of Object::Accessor might add.</p> <h2>DBIx::Simple::OO</h2>
<p>DBIx::Simple::OO is a third party module by Jos Boumans that provided &quot;object&quot; and &quot;objects&quot; to DBIx::Simple. Similar functionality is now built in, in part inspired by DBIx::Simple:OO.</p>
<p>Using DBIx::Simple 1.33 or newer together with DBIx::Simple::OO 0.01 will result in method name clash. DBIx::Simple::Result::RowObject was written to be compatible with DBIx::Simple::OO::Item, except for the name, so &quot;isa&quot; calls still need to be changed.</p>
<p>In practice, DBIx::Simple 1.33 makes DBIx::Simple::OO obsolete.</p> <h2>AUTHOR</h2>
<p>Juerd Waalboer &lt;juerd@cpan.org&gt; &lt;http://juerd.nl/&gt;</p> <h2>SEE ALSO</h2>
<p>DBIx::Simple</p>
