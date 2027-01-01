---
title: "YAML::PP::Schema::Perl(3)"
name: "yaml-pp-schema-perl"
section: "3"
letter: "y"
url: "/docs/linux/man/3-yaml-pp-schema-perl/"
description: "YAML::PP::Schema::Perl – Schema for serializing perl objects and special types"
---

<p>YAML::PP::Schema::Perl – Schema for serializing perl objects and special types</p> <h2>SYNOPSIS</h2>
<pre><code>    use YAML::PP;
    # This can be dangerous when loading untrusted YAML!
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ + Perl /] );
    # or
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ Core Perl /] );
    my $yaml = $yp-&gt;dump_string(sub { return 23 });
    # loading code references
    # This is very dangerous when loading untrusted YAML!!
    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ + Perl +loadcode /] );
    my $code = $yp-&gt;load_string(&lt;&lt;'EOM');
    --- !perl/code |
        {
            use 5.010;
            my ($name) = @_;
            say "Hello $name!";
        }
    EOM
    $code-&gt;("Ingy");</code></pre><h2>DESCRIPTION</h2>
<p>This schema allows you to load and dump perl objects and special types.</p>
<p>Please note that loading objects of arbitrary classes can be dangerous in Perl. You have to load the modules yourself, but if an exploitable module is loaded and an object is created, its &quot;DESTROY&quot; method will be called when the object falls out of scope. File::Temp is an example that can be exploitable and might remove arbitrary files.</p>
<p>Dumping code references is on by default, but not loading (because that is easily exploitable since it's using string &quot;eval&quot;).</p> <h3>Tag Styles</h3>
<p>You can define the style of tags you want to support:</p>

<pre>    my $yp_perl_two_one = YAML::PP-&gt;new(
        schema =&gt; [qw/ + Perl tags=!!perl+!perl /],
    );
</pre>
<dl> 
<dt>&quot;!perl&quot; (default)</dt> 
<dd>Only &quot;!perl/type&quot; tags are supported.</dd> 
<dt>&quot;!!perl&quot;</dt> 
<dd>Only &quot;!!perl/type&quot; tags are supported.</dd> 
<dt>&quot;!perl+!!perl&quot;</dt> 
<dd>Both &quot;!perl/type&quot; and &quot;!!perl/tag&quot; are supported when loading. When dumping, &quot;!perl/type&quot; is used.</dd> 
<dt>&quot;!!perl+!perl&quot;</dt> 
<dd>Both &quot;!perl/type&quot; and &quot;!!perl/tag&quot; are supported when loading. When dumping, &quot;!!perl/type&quot; is used.</dd>
</dl>
<p>YAML.pm, YAML::Syck and YAML::XS are using &quot;!!perl/type&quot; when dumping.</p>
<p>YAML.pm and YAML::Syck are supporting both &quot;!perl/type&quot; and &quot;!!perl/type&quot; when loading. YAML::XS currently only supports the latter.</p> <h3>Allow only certain classes</h3>
<p>Since v0.017</p>
<p>Blessing arbitrary objects can be dangerous. Maybe you want to allow blessing only specific classes and ignore others. For this you have to instantiate a Perl Schema object first and use the &quot;classes&quot; option.</p>
<p>Currently it only allows a list of strings:</p>

<pre>    my $perl = YAML::PP::Schema::Perl-&gt;new(
        classes =&gt; ['Foo', 'Bar'],
    );
    my $yp = YAML::PP::Perl-&gt;new(
        schema =&gt; [qw/ + /, $perl],
    );
</pre>
<p>Allowed classes will be loaded and dumped as usual. The others will be ignored.</p>
<p>If you want to allow no objects at all, pass an empty array ref.</p> <h3>EXAMPLES</h3>
<p>This is a list of the currently supported types and how they are dumped into YAML:</p>
<dl> 
<dt>array</dt> 
<dd> <pre>        # Code
        [
            qw/ one two three four /
        ]
        # YAML
        ---
        - one
        - two
        - three
        - four
    </pre> </dd> 
<dt>array_blessed</dt> 
<dd> <pre>        # Code
        bless [
            qw/ one two three four /
        ], &quot;Just::An::Arrayref&quot;
        # YAML
        --- !perl/array:Just::An::Arrayref
        - one
        - two
        - three
        - four
    </pre> </dd> 
<dt>circular</dt> 
<dd> <pre>        # Code
        my $circle = bless [ 1, 2 ], 'Circle';
        push @$circle, $circle;
        $circle;
        # YAML
        --- &amp;1 !perl/array:Circle
        - 1
        - 2
        - *1
    </pre> </dd> 
<dt>coderef</dt> 
<dd> <pre>        # Code
        sub {
            my (%args) = @_;
            return $args{x} + $args{y};
        }
        # YAML
        --- !perl/code |-
          {
              use warnings;
              use strict;
              (my(%args) = @_);
              (return ($args{'x'} + $args{'y'}));
          }
    </pre> </dd> 
<dt>coderef_blessed</dt> 
<dd> <pre>        # Code
        bless sub {
            my (%args) = @_;
            return $args{x} - $args{y};
        }, &quot;I::Am::Code&quot;
        # YAML
        --- !perl/code:I::Am::Code |-
          {
              use warnings;
              use strict;
              (my(%args) = @_);
              (return ($args{'x'} - $args{'y'}));
          }
    </pre> </dd> 
<dt>hash</dt> 
<dd> <pre>        # Code
        {
            U =&gt; 2,
            B =&gt; 52,
        }
        # YAML
        ---
        B: 52
        U: 2
    </pre> </dd> 
<dt>hash_blessed</dt> 
<dd> <pre>        # Code
        bless {
            U =&gt; 2,
            B =&gt; 52,
        }, 'A::Very::Exclusive::Class'
        # YAML
        --- !perl/hash:A::Very::Exclusive::Class
        B: 52
        U: 2
    </pre> </dd> 
<dt>refref</dt> 
<dd> <pre>        # Code
        my $ref = { a =&gt; 'hash' };
        my $refref = \$ref;
        $refref;
        # YAML
        --- !perl/ref
        =:
          a: hash
    </pre> </dd> 
<dt>refref_blessed</dt> 
<dd> <pre>        # Code
        my $ref = { a =&gt; 'hash' };
        my $refref = bless \$ref, 'Foo';
        $refref;
        # YAML
        --- !perl/ref:Foo
        =:
          a: hash
    </pre> </dd> 
<dt>regexp</dt> 
<dd> <pre>        # Code
        my $string = 'unblessed';
        qr{$string}
        # YAML
        --- !perl/regexp unblessed
    </pre> </dd> 
<dt>regexp_blessed</dt> 
<dd> <pre>        # Code
        my $string = 'blessed';
        bless qr{$string}, &quot;Foo&quot;
        # YAML
        --- !perl/regexp:Foo blessed
    </pre> </dd> 
<dt>scalarref</dt> 
<dd> <pre>        # Code
        my $scalar = &quot;some string&quot;;
        my $scalarref = \$scalar;
        $scalarref;
        # YAML
        --- !perl/scalar
        =: some string
    </pre> </dd> 
<dt>scalarref_blessed</dt> 
<dd> <pre>        # Code
        my $scalar = &quot;some other string&quot;;
        my $scalarref = bless \$scalar, 'Foo';
        $scalarref;
        # YAML
        --- !perl/scalar:Foo
        =: some other string
    </pre> </dd>
</dl> <h3>METHODS</h3>
<dl> 
<dt>new</dt> 
<dd> <pre>    my $perl = YAML::PP::Schema::Perl-&gt;new(
        tags =&gt; &quot;!perl&quot;,
        classes =&gt; ['MyClass'],
        loadcode =&gt; 1,
        dumpcode =&gt; 1,
    );
    </pre> <p>The constructor recognizes the following options:</p> </dd>
</dl> <dl> 
<dt>tags</dt> 
<dd>Default: '&quot;!perl&quot;' <p>See &quot;Tag Styles&quot;</p> </dd> 
<dt>classes</dt> 
<dd>Default: &quot;undef&quot; <p>Since: v0.017</p> <p>Accepts an array ref of class names</p> </dd> 
<dt>loadcode</dt> 
<dd>Default: 0</dd> 
<dt>dumpcode</dt> 
<dd>Default: 1  <pre>    my $yp = YAML::PP-&gt;new( schema =&gt; [qw/ + Perl -dumpcode /] );
    </pre> </dd>
</dl> 
<dl> 
<dt>register</dt> 
<dd>A class method called by YAML::PP::Schema</dd> 
<dt>construct_ref, represent_ref</dt> 
<dd>Perl variables of the type &quot;REF&quot; are represented in yaml like this:  <pre>    --- !perl/ref
    =:
      a: 1
    </pre> <p>&quot;construct_ref&quot; returns the perl data:</p>  <pre>    my $data = YAML::PP::Schema::Perl-&gt;construct_ref([ '=', { some =&gt; 'data' } );
    my $data = \{ a =&gt; 1 };
    </pre> <p>&quot;represent_ref&quot; turns a &quot;REF&quot; variable into a YAML mapping:</p>  <pre>    my $data = YAML::PP::Schema::Perl-&gt;represent_ref(\{ a =&gt; 1 });
    my $data = { '=' =&gt; { a =&gt; 1 } };
    </pre> </dd> 
<dt>construct_scalar, represent_scalar</dt> 
<dd>Perl variables of the type &quot;SCALAR&quot; are represented in yaml like this:  <pre>    --- !perl/scalar
    =: string
    </pre> <p>&quot;construct_scalar&quot; returns the perl data:</p>  <pre>    my $data = YAML::PP::Schema::Perl-&gt;construct_ref([ '=', 'string' );
    my $data = \'string';
    </pre> <p>&quot;represent_scalar&quot; turns a &quot;SCALAR&quot; variable into a YAML mapping:</p>  <pre>    my $data = YAML::PP::Schema::Perl-&gt;represent_scalar(\'string');
    my $data = { '=' =&gt; 'string' };
    </pre> </dd> 
<dt>construct_regex, represent_regex</dt> 
<dd>&quot;construct_regex&quot; returns a &quot;qr{}&quot; object from the YAML string:  <pre>    my $qr = YAML::PP::Schema::Perl-&gt;construct_regex('foo.*');
    </pre> <p>&quot;represent_regex&quot; returns a string representing the regex object:</p>  <pre>    my $string = YAML::PP::Schema::Perl-&gt;represent_regex(qr{...});
    </pre> </dd> 
<dt>evaluate_code, represent_code</dt> 
<dd>&quot;evaluate_code&quot; returns a code reference from a string. The string must start with a &quot;{&quot; and end with a &quot;}&quot;.  <pre>    my $code = YAML::PP::Schema::Perl-&gt;evaluate_code('{ return 23 }');
    </pre> <p>&quot;represent_code&quot; returns a string representation of the code reference with the help of B::Deparse:</p>  <pre>    my $string = YAML::PP::Schema::Perl-&gt;represent_code(sub { return 23 });
    </pre> </dd> 
<dt>construct_glob, represent_glob</dt> 
<dd>&quot;construct_glob&quot; returns a glob from a hash.  <pre>    my $glob = YAML::PP::Schema::Perl-&gt;construct_glob($hash);
    </pre> <p>&quot;represent_glob&quot; returns a hash representation of the glob.</p>  <pre>    my $hash = YAML::PP::Schema::Perl-&gt;represent_glob($glob);
    </pre> </dd> 
<dt>object</dt> 
<dd>Does the same as &quot;bless&quot;:  <pre>    my $object = YAML::PP::Schema::Perl-&gt;object($data, $class);
    </pre> </dd>
</dl>
