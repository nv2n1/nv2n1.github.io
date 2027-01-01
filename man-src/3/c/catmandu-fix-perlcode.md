---
title: "Catmandu::Fix::perlcode(3)"
name: "catmandu-fix-perlcode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-catmandu-fix-perlcode/"
description: "Catmandu::Fix::perlcode – execute Perl code as fix function"
---

<p>Catmandu::Fix::perlcode – execute Perl code as fix function</p> <h2>DESCRIPTION</h2>
<p>Use this fix in the Catmandu fix language to make use of a Perl script:</p>

<pre>    perlcode(myscript.pl)
</pre>
<p>The script (here &quot;myscript.pl&quot;) must return a code reference:</p>

<pre>    sub {
        my $data = shift;
        $data-&gt;{testing} = 1 ; # modify the item
        return $data;          # and return the data
    }
</pre>
<p>When not using the fix language this</p>

<pre>    my $fixer = Catmandu::Fix-&gt;new( fixes =&gt; [ do 'myscript.pl' ] );
    $fixer-&gt;fix( $item );
</pre>
<p>is roughly equivalent to:</p>

<pre>    my $code = do 'myscript.pl';
    $item = $code-&gt;( $item )
</pre>
<p>All scripts are cached based on their filename, so using this fix multiple times will only load each given script once.</p>
<p>The code reference gets passed a second value to reject selected items such as possible with see Catmandu::Fix::reject:</p>

<pre>    sub {
        my ($data, $reject) = @_;
        if ($data-&gt;{my_field} eq 'OK') {
            return $data;    # return the data and continue processing
        }
        else {
            return $reject;  # return the reject flag to ignore this record
        }
    }
</pre> <h2>SEE ALSO</h2>
<p>Catmandu::Fix::code, Catmandu::Fix::cmd</p>
