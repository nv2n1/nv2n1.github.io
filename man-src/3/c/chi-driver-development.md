---
title: "CHI::Driver::Development(3)"
name: "chi-driver-development"
section: "3"
letter: "c"
url: "/docs/linux/man/3-chi-driver-development/"
description: "CHI::Driver::Development – Manual for developing new CHI drivers"
---

<p>CHI::Driver::Development – Manual for developing new CHI drivers</p> <h2>VERSION</h2>
<p>version 0.61</p> <h2>SYNOPSIS</h2>
<pre><code>    package CHI::Driver::MyDriver;
    use Moo;
    use strict;
    use warnings;
    extends 'CHI::Driver';
    has ...;
    sub fetch {
        my ( $self, $key ) = @_;
    }
    sub store {
        my ( $self, $key, $data[, $expires_in] ) = @_;
    }
    sub remove {
        my ( $self, $key ) = @_;
    }
    sub clear {
        my ($self) = @_;
    }
    sub get_keys {
        my ($self) = @_;
    }
    sub get_namespaces {
        my ($self) = @_;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This document describes how to implement a new CHI driver.</p>
<p>The easiest way to start is to look at existing drivers, such as CHI::Driver::Memory and CHI::Driver::FastMmap.</p> <h2>NAMING</h2>
<p>If you are going to publicly release your driver, call it 'CHI::Driver::<i>something</i>' so that users can create it with</p>

<pre>    CHI-&gt;new(driver =&gt; 'I&lt;something&gt;');
</pre>
<p>If it's an internal driver, you can call it whatever you like and create it like</p>

<pre>    CHI-&gt;new(driver =&gt; '+My::Internal::CHI::Driver');
</pre> <h2>MOO / MOOSE</h2>
<p>CHI driver classes must be Moo or Moose based to be fully functional, since we use Moose roles to implement various features. For backward compatibility, non-Moo/Moose drivers will still work at a basic level, but you will see an error if using any feature requiring a role.</p>
<p>All drivers must directly or indirectly extend CHI::Driver.</p> <h2>NAMESPACE</h2>
<p>All cache handles have an assigned namespace that you can access with &quot;$self-&gt;namespace&quot;. You should use the namespace to partition your data store. That is, two cache objects with different namespaces should be able to access the same key without any collision.</p>
<p>Examples:</p>
<ul> <li>The Memory driver uses a separate sub-hash inside its main memory hash for each namespace.</li> <li>The File driver uses a separate top-level directory for each namespace.</li> <li>The FastMmap driver uses a separate Cache::FastMmap file for each namespace.</li>
</ul> <h2>METHODS</h2> <h3>Required methods</h3>
<p>The following methods have no default implementation, and MUST be defined by your subclass:</p>
<dl> 
<dt>store ( $self, $key, $data[, $expires_in] )</dt> 
<dd>Associate <i></i><i>$data</i><i></i> with <i></i><i>$key</i><i></i> in the namespace, overwriting any existing entry. Called by &quot;set&quot;. <i></i><i>$data</i><i></i> will contain any necessary metadata, including expiration options, so you can just store it as a single block. <p><i></i><i>$expires_in</i><i></i> is optionally the number of seconds from now when the entry will expire. This will only be passed if &quot;expires_on_backend&quot; in CHI is set. If your driver does not support expiration, or if you'd rather just let CHI manage expiration, you can ignore this.</p> </dd> 
<dt>fetch ( $self, $key )</dt> 
<dd>Returns the data associated with <i></i><i>$key</i><i></i> in the namespace. Called by &quot;get&quot;. The main CHI::Driver superclass will take care of extracting out metadata like expiration options and determining if the value has expired.</dd> 
<dt>remove ( $self, $key )</dt> 
<dd>Remove the data associated with the <i></i><i>$key</i><i></i> in the namespace.</dd> 
<dt>clear ( $self )</dt> 
<dd>Remove all data associated with the namespace. (Technically not required, but the default implementation, which iterates over all keys and calls &quot;remove&quot; for each, is very inefficient).</dd>
</dl> <h3>Overridable methods</h3>
<p>The following methods have a default implementation, but MAY be overridden by your subclass:</p>
<dl> 
<dt>BUILD ( $self, $options )</dt> 
<dd>Define the BUILD method if you want to process any options specific to your driver. This is a standard Moo/Moose feature.</dd> 
<dt>fetch_multi_hashref ( $keys )</dt> 
<dd>Override this if you want to efficiently process multiple fetches. Return a hash reference from keys to fetched data. If a key is not available, it may be left out of the hash or paired with undef. The default method will iterate over <i></i><i>$keys</i><i></i> and call fetch for each. <p>This method is called by get_multi_arrayref and get_multi_hashref.</p> </dd> 
<dt>store_multi ( $key_data, $options )</dt> 
<dd>Override this if you want to efficiently process multiple stores. <i></i><i>$key_data</i><i></i> is a hash of keys and data that should be stored. The default will iterate over <i></i><i>$key_data</i><i></i> and call store for each pair. <p>This method is called by set_multi.</p> </dd>
</dl> <h3>Optional methods</h3>
<p>The following methods have no default implementation, and MAY be defined by your subclass, but are not required for basic cache operations.</p>
<dl> 
<dt>get_keys ( $self )</dt> 
<dd>Return all keys in the namespace. It is acceptable to either include or omit expired keys.</dd> 
<dt>get_namespaces ( $self )</dt> 
<dd>Return namespaces associated with the cache. It is acceptable to either include or omit namespaces with no valid keys.</dd>
</dl> <h2>DISCARD POLICIES</h2>
<p>You can create new discard policies for size aware caches, to choose items to discard when the cache gets full. For example, the Memory driver implements an LRU policy.</p>
<p>To implement a discard policy <i>foo</i>, define a subroutine <i>discard_policy_foo</i>, which takes a driver object and returns a closure that returns one key each time it is called. The closure should maintain state so that each key is only returned once.</p>
<p>For example, here's the Memory driver's LRU implementation. It utilizes a hash containing the last used time for each key.</p>

<pre>   sub discard_policy_lru {
       my ($self) = @_;
   
       my $last_used_time = $self-&gt;{metadata_for_namespace}-&gt;{last_used_time};
       my @keys_in_lru_order =
         sort { $last_used_time-&gt;{$a} &lt;=&gt; $last_used_time-&gt;{$b} } $self-&gt;get_keys;
       return sub {
           shift(@keys_in_lru_order);
       };
   }
</pre>
<p>You can set the default discard policy for your driver by overriding default_discard_policy; otherwise the default is 'arbitrary'.</p>

<pre>   sub default_discard_policy { 'lru' }
</pre> <h2>TESTING</h2>
<p>CHI has a standard set of unit tests that should be used to ensure your driver is fully implementing the CHI API.</p>
<p>To use CHI's tests (replacing <i>MyDriver</i> with the name of your driver):</p>
<ul> <li>Install Test::Class and add it to the build dependencies for your distribution.</li> <li>Add a module called <i>CHI::Driver::MyDriver::t::CHIDriverTests</i> to your distribution containing:  <pre>    package CHI::Driver::MyDriver::t::CHIDriverTests;
    use strict;
    use warnings;
    use CHI::Test;
    use base qw(CHI::t::Driver);
    sub testing_driver_class { 'CHI::Driver::MyDriver' }
    sub new_cache_options {
        my $self = shift;
        return (
            $self-&gt;SUPER::new_cache_options(),
            # Any necessary CHI-&gt;new parameters for your test driver
        );
    }
    1;
    </pre> </li> <li>Add a test script called <i>t/CHI-driver-tests.t</i> to your distribution containing:  <pre>    #!perl -w
    use strict;
    use warnings;
    use CHI::Driver::MyDriver::t::CHIDriverTests;
    CHI::Driver::MyDriver::t::CHIDriverTests-&gt;runtests;
    </pre> </li> <li>You may need to override other methods in <i>CHI::Driver::MyDriver::t::CHIDriverTests</i>, e.g. to skip tests that do not apply to your driver. See CHI::t::Driver::Memory and CHI::t::Driver::File in this distribution for examples.</li>
</ul> <h3>Test cleanup</h3>
<p>You are responsible for cleaning up your datastore after tests are done. The easiest way to do this is to place your datastore wholly inside a temporary directory, or use a guard to remove it at process end.</p>
<p>For example, the File, FastMmap, and DBI tests place all data inside a tempdir that is automatically cleaned up at process end.</p> <h2>SEE ALSO</h2>
<p>CHI</p> <h2>AUTHOR</h2>
<p>Jonathan Swartz &lt;swartz@pobox.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2021 by Jonathan Swartz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
