---
title: "CPANPLUS::Internals(3)"
name: "cpanplus-internals"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpanplus-internals/"
description: "CPANPLUS::Internals – CPANPLUS internals"
---

<p>CPANPLUS::Internals – CPANPLUS internals</p> <h2>SYNOPSIS</h2>
<pre><code>    my $internals   = CPANPLUS::Internals-&gt;_init( _conf =&gt; $conf );
    my $backend     = CPANPLUS::Internals-&gt;_retrieve_id( $ID );</code></pre><h2>DESCRIPTION</h2>
<p>This module is the guts of CPANPLUS -- it inherits from all other modules in the CPANPLUS::Internals::* namespace, thus defying normal rules of OO programming -- but if you're reading this, you already know what's going on ;)</p>
<p>Please read the &quot;CPANPLUS::Backend&quot; documentation for the normal API.</p> <h2>ACCESSORS</h2>
<dl> 
<dt>_conf</dt> 
<dd>Get/set the configure object</dd> 
<dt>_id</dt> 
<dd>Get/set the id</dd>
</dl> <h2>METHODS</h2> <h3>$internals = CPANPLUS::Internals-&gt;_init( _conf =&gt; CONFIG_OBJ )</h3>
<p>&quot;_init&quot; creates a new CPANPLUS::Internals object.</p>
<p>You have to pass it a valid &quot;CPANPLUS::Configure&quot; object.</p>
<p>Returns the object on success, or dies on failure.</p> <h3>$bool = $internals-&gt;_flush( list =&gt; \@caches )</h3>
<p>Flushes the designated caches from the &quot;CPANPLUS&quot; object.</p>
<p>Returns true on success, false if one or more caches could not be be flushed.</p> <h3>$bool = $internals-&gt;_register_callback( name =&gt; CALLBACK_NAME, code =&gt; CODEREF );</h3>
<p>Registers a callback for later use by the internal libraries.</p>
<p>Here is a list of the currently used callbacks:</p>
<dl> 
<dt>install_prerequisite</dt> 
<dd>Is called when the user wants to be &quot;asked&quot; about what to do with prerequisites. Should return a boolean indicating true to install the prerequisite and false to skip it.</dd> 
<dt>send_test_report</dt> 
<dd>Is called when the user should be prompted if he wishes to send the test report. Should return a boolean indicating true to send the test report and false to skip it.</dd> 
<dt>munge_test_report</dt> 
<dd>Is called when the test report message has been composed, giving the user a chance to programmatically alter it. Should return the (munged) message to be sent.</dd> 
<dt>edit_test_report</dt> 
<dd>Is called when the user should be prompted to edit test reports about to be sent out by Test::Reporter. Should return a boolean indicating true to edit the test report in an editor and false to skip it.</dd> 
<dt>proceed_on_test_failure</dt> 
<dd>Is called when 'make test' or 'Build test' fails. Should return a boolean indicating whether the install should continue even if the test failed.</dd> 
<dt>munge_dist_metafile</dt> 
<dd>Is called when the &quot;CPANPLUS::Dist::*&quot; metafile is created, like &quot;control&quot; for &quot;CPANPLUS::Dist::Deb&quot;, giving the user a chance to programmatically alter it. Should return the (munged) text to be written to the metafile.</dd>
</dl> <h3>$bool = $internals-&gt;_add_to_includepath( directories =&gt; \@dirs )</h3>
<p>Adds a list of directories to the include path. This means they get added to @INC as well as $ENV{PERL5LIB}.</p>
<p>Returns true on success, false on failure.</p> <h3>$bool = $internals-&gt;_add_to_path( directories =&gt; \@dirs )</h3>
<p>Adds a list of directories to the PATH, but only if they actually contain anything.</p>
<p>Returns true on success, false on failure.</p> <h3>$id = CPANPLUS::Internals-&gt;_last_id</h3>
<p>Return the id of the last object stored.</p> <h3>$id = CPANPLUS::Internals-&gt;_store_id( $internals )</h3>
<p>Store this object; return its id.</p> <h3>$obj = CPANPLUS::Internals-&gt;_retrieve_id( $ID )</h3>
<p>Retrieve an object based on its ID -- return false on error.</p> <h3>CPANPLUS::Internals-&gt;_remove_id( $ID )</h3>
<p>Remove the object marked by $ID from storage.</p> <h3>@objs = CPANPLUS::Internals-&gt;_return_all_objects</h3>
<p>Return all stored objects.</p>
