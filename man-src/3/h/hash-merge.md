---
title: "Hash::Merge(3)"
name: "hash-merge"
section: "3"
letter: "h"
url: "/docs/linux/man/3-hash-merge/"
description: "Hash::Merge – Merges arbitrarily deep hashes into a single hash"
---

<p>Hash::Merge – Merges arbitrarily deep hashes into a single hash</p> <h2>SYNOPSIS</h2>
<pre><code>    my %a = (
        'foo'    =&gt; 1,
        'bar'    =&gt; [qw( a b e )],
        'querty' =&gt; { 'bob' =&gt; 'alice' },
    );
    my %b = (
        'foo'    =&gt; 2,
        'bar'    =&gt; [qw(c d)],
        'querty' =&gt; { 'ted' =&gt; 'margeret' },
    );
    
    my %c = %{ merge( \%a, \%b ) };
    
    Hash::Merge::set_behavior('RIGHT_PRECEDENT');
    
    # This is the same as above
    
    Hash::Merge::add_behavior_spec(
        {   'SCALAR' =&gt; {
                'SCALAR' =&gt; sub { $_[1] },
                'ARRAY'  =&gt; sub { [ $_[0], @{ $_[1] } ] },
                'HASH'   =&gt; sub { $_[1] },
            },
            'ARRAY' =&gt; {
                'SCALAR' =&gt; sub { $_[1] },
                'ARRAY'  =&gt; sub { [ @{ $_[0] }, @{ $_[1] } ] },
                'HASH'   =&gt; sub { $_[1] },
            },
            'HASH' =&gt; {
                'SCALAR' =&gt; sub { $_[1] },
                'ARRAY'  =&gt; sub { [ values %{ $_[0] }, @{ $_[1] } ] },
                'HASH'   =&gt; sub { Hash::Merge::_merge_hashes( $_[0], $_[1] ) },
            },
        },
        'My Behavior',
    );
    
    # Also there is OO interface.
    
    my $merger = Hash::Merge-&gt;new('LEFT_PRECEDENT');
    my %c = %{ $merger-&gt;merge( \%a, \%b ) };
    
    # All behavioral changes (e.g. $merge-&gt;set_behavior(...)), called on an object remain specific to that object
    # The legacy "Global Setting" behavior is respected only when new called as a non-OO function.
    # re-use globally specified behavior
    my $merger = Hash::Merge-&gt;new();
    $merger-&gt;add_behavior_spec(Hash::Merge::get_behavior_spec("My Behavior"), "My Behavior");
    my %c = %{ $merger-&gt;merge( \%a, \%b ) };
    # re-use externally specified behavior
    use Hash::Merge::Extra ();
    my $merger = Hash::Merge-&gt;new();
    $merger-&gt;add_behavior_spec(Hash::Merge::Extra::L_REPLACE, "L_REPLACE");
    my %c = %{ $merger-&gt;merge( \%a, \%b ) };</code></pre><h2>DESCRIPTION</h2>
<p>Hash::Merge merges two arbitrarily deep hashes into a single hash. That is, at any level, it will add non-conflicting key-value pairs from one hash to the other, and follows a set of specific rules when there are key value conflicts (as outlined below). The hash is followed recursively, so that deeply nested hashes that are at the same level will be merged when the parent hashes are merged. <b>Please note that self-referencing</b> <b>hashes, or recursive references, are not handled well by this method.</b></p>
<p>Values in hashes are considered to be either ARRAY references, HASH references, or otherwise are treated as SCALARs. By default, the data passed to the merge function will be cloned using the Clone module; however, if necessary, this behavior can be changed to use as many of the original values as possible. (See &quot;set_clone_behavior&quot;).</p>
<p>Because there are a number of possible ways that one may want to merge values when keys are conflicting, Hash::Merge provides several preset methods for your convenience, as well as a way to define you own. These are (currently):</p>
<dl> 
<dt>Left Precedence</dt> 
<dd>This is the default behavior. <p>The values buried in the left hash will never be lost; any values that can be added from the right hash will be attempted.</p>  <pre>    my $merge = Hash::Merge-&gt;new();
    my $merge = Hash::Merge-&gt;new('LEFT_PRECEDENT');
    $merge-&gt;set_behavior('LEFT_PRECEDENT');
    Hash::Merge::set_behavior('LEFT_PRECEDENT');
    </pre> </dd> 
<dt>Right Precedence</dt> 
<dd>Same as Left Precedence, but with the right hash values never being lost  <pre>    my $merge = Hash::Merge-&gt;new('RIGHT_PRECEDENT');
    $merge-&gt;set_behavior('RIGHT_PRECEDENT');
    Hash::Merge::set_behavior('RIGHT_PRECEDENT');
    </pre> </dd> 
<dt>Storage Precedence</dt> 
<dd>If conflicting keys have two different storage mediums, the 'bigger' medium will win; arrays are preferred over scalars, hashes over either. The other medium will try to be fitted in the other, but if this isn't possible, the data is dropped.  <pre>    my $merge = Hash::Merge-&gt;new('STORAGE_PRECEDENT');
    $merge-&gt;set_behavior('STORAGE_PRECEDENT');
    Hash::Merge::set_behavior('STORAGE_PRECEDENT');
    </pre> </dd> 
<dt>Retainment Precedence</dt> 
<dd>No data will be lost; scalars will be joined with arrays, and scalars and arrays will be 'hashified' to fit them into a hash.  <pre>    my $merge = Hash::Merge-&gt;new('RETAINMENT_PRECEDENT');
    $merge-&gt;set_behavior('RETAINMENT_PRECEDENT');
    Hash::Merge::set_behavior('RETAINMENT_PRECEDENT');
    </pre> </dd>
</dl>
<p>Specific descriptions of how these work are detailed below.</p>
<dl> 
<dt>merge ( &lt;hashref&gt;, &lt;hashref&gt; )</dt> 
<dd>Merges two hashes given the rules specified. Returns a reference to the new hash.</dd> 
<dt>_hashify( &lt;scalar&gt;|&lt;arrayref&gt; ) -- INTERNAL FUNCTION</dt> 
<dd>Returns a reference to a hash created from the scalar or array reference, where, for the scalar value, or each item in the array, there is a key and it's value equal to that specific value. Example, if you pass scalar '3', the hash will be { 3 =&gt; 3 }.</dd> 
<dt>_merge_hashes( &lt;hashref&gt;, &lt;hashref&gt; ) -- INTERNAL FUNCTION</dt> 
<dd>Actually does the key-by-key evaluation of two hashes and returns the new merged hash. Note that this recursively calls &quot;merge&quot;.</dd> 
<dt>set_clone_behavior( &lt;scalar&gt; )</dt> 
<dd>Sets how the data cloning is handled by Hash::Merge. If this is true, then data will be cloned; if false, then original data will be used whenever possible. By default, cloning is on (set to true).</dd> 
<dt>get_clone_behavior( )</dt> 
<dd>Returns the current behavior for data cloning.</dd> 
<dt>set_behavior( &lt;scalar&gt; )</dt> 
<dd>Specify which built-in behavior for merging that is desired. The scalar must be one of those given below.</dd> 
<dt>get_behavior( )</dt> 
<dd>Returns the behavior that is currently in use by Hash::Merge.</dd> 
<dt>specify_behavior( &lt;hashref&gt;, [&lt;name&gt;] ) [deprecated]</dt> 
<dd>Alias for &quot;add_behavior_spec&quot;.</dd> 
<dt>add_behavior_spec( &lt;hashref&gt;, [&lt;name&gt;] )</dt> 
<dd>Add a custom merge behavior spec for Hash::Merge. This must be a hashref defined with (at least) 3 keys, SCALAR, ARRAY, and HASH; each of those keys must have another hashref with (at least) the same 3 keys defined. Furthermore, the values in those hashes must be coderefs. These will be called with two arguments, the left and right values for the merge. Your coderef should return either a scalar or an array or hash reference as per your planned behavior. If necessary, use the functions _hashify and _merge_hashes as helper functions for these. For example, if you want to add the left SCALAR to the right ARRAY, you can have your behavior specification include:  <pre>    %spec = ( ...SCALAR =&gt; { ARRAY =&gt; sub { [ $_[0], @$_[1] ] }, ... } } );
    </pre> <p>Note that you can import _hashify and _merge_hashes into your program's namespace with the 'custom' tag.</p> </dd> 
<dt>get_behavior_spec( [&lt;name&gt;] )</dt> 
<dd>Return a previously defined merge behavior spec. If name ism't specified, the same default as add_behavior_spec is applied. <p>If no such name is known referring to an behavior spec, nothing is returned.</p> </dd>
</dl> <h2>BUILT-IN BEHAVIORS</h2>
<p>Here is the specifics on how the current internal behaviors are called, and what each does. Assume that the left value is given as $a, and the right as $b (these are either scalars or appropriate references)</p>

<pre>    LEFT TYPE    RIGHT TYPE    LEFT_PRECEDENT       RIGHT_PRECEDENT
     SCALAR       SCALAR        $a                   $b
     SCALAR       ARRAY         $a                   ( $a, @$b )
     SCALAR       HASH          $a                   %$b
     ARRAY        SCALAR        ( @$a, $b )          $b
     ARRAY        ARRAY         ( @$a, @$b )         ( @$a, @$b )
     ARRAY        HASH          ( @$a, values %$b )  %$b 
     HASH         SCALAR        %$a                  $b
     HASH         ARRAY         %$a                  ( values %$a, @$b )
     HASH         HASH          merge( %$a, %$b )    merge( %$a, %$b )
    LEFT TYPE    RIGHT TYPE    STORAGE_PRECEDENT    RETAINMENT_PRECEDENT
     SCALAR       SCALAR        $a                   ( $a ,$b )
     SCALAR       ARRAY         ( $a, @$b )          ( $a, @$b )
     SCALAR       HASH          %$b                  merge( hashify( $a ), %$b )
     ARRAY        SCALAR        ( @$a, $b )          ( @$a, $b )
     ARRAY        ARRAY         ( @$a, @$b )         ( @$a, @$b )
     ARRAY        HASH          %$b                  merge( hashify( @$a ), %$b )
     HASH         SCALAR        %$a                  merge( %$a, hashify( $b ) )
     HASH         ARRAY         %$a                  merge( %$a, hashify( @$b ) )
     HASH         HASH          merge( %$a, %$b )    merge( %$a, %$b )
</pre>
<p>(*) note that merge calls _merge_hashes, hashify calls _hashify.</p> <h2>AUTHOR</h2>
<p>Michael K. Neylon &lt;mneylon-pm@masemware.com&gt;, Daniel Muey &lt;dmuey@cpan.org&gt;, Jens Rehsack &lt;rehsack@cpan.org&gt;, Stefan Hermes &lt;hermes@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2001,2002 Michael K. Neylon. All rights reserved. Copyright (c) 2013-2020 Jens Rehsack. All rights reserved. Copyright (c) 2017-2020 Stefan Hermes. All rights reserved.</p>
<p>This library is free software. You can redistribute it and/or modify it under the same terms as Perl itself.</p>
