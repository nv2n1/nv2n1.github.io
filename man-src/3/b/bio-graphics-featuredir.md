---
title: "Bio::Graphics::FeatureDir(3)"
name: "bio-graphics-featuredir"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio-graphics-featuredir/"
description: "Bio::Graphics::FeatureDir – A directory of feature files and conf files"
---

<p>Bio::Graphics::FeatureDir -- A directory of feature files and conf files</p> <h2>SYNOPSIS</h2>
<pre><code> my $fd = Bio::Graphics::FeatureDir-&gt;new('/path/to/dir');
 $fd-&gt;add_file('tracks.conf');
 $fd-&gt;add_file('foo.gff3');
 $fd-&gt;add_file('foo.wig');
 $fd-&gt;add_fh(\*STDIN);
 
 my $option   = $fd-&gt;setting('EST' =&gt; 'bgcolor');
 my @features = $fd-&gt;get_features_by_name('M101');</code></pre><h2>DESCRIPTION</h2>
<p>This class implements most of the methods of Bio::Graphics::FeatureFile, but stores the data files and features in a directory indexed by the Bio::DB::SeqFeature::Store::berkeleydb adaptor. Therefore it is fast.</p> <h3>Methods</h3>
<dl> 
<dt>$fd = Bio::Graphics::FeatureDir-&gt;new('/path/to/dir');</dt> 
 
<dt>$fd = Bio::Graphics::FeatureDir-&gt;new(-dir =&gt; '/path/to/dir');</dt> 
<dd>Create a new FeatureDir, based in the indicated directory. In addition to the -dir directory argument, it takes any of the options that can be passed to Bio::Graphics::FeatureFile except for the -file and -text arguments;</dd> 
<dt>$db-&gt;_init_featuredb</dt> 
<dd>Internal method. Initializes the underlying feature database.</dd> 
<dt>$db-&gt;_init_conf</dt> 
<dd>Internal method -- initialize the configuration file(s)</dd> 
<dt>$created = $db-&gt;_maybe_create_dir($dir)</dt> 
<dd>Create $dir and its parents if it doesn't exist. Return true if the directory was created. Throws an exception on filesystem errors.</dd> 
<dt>$dir = $db-&gt;dir</dt> 
<dd>Returns the base directory.</dd> 
<dt>$conf = $db-&gt;conf</dt> 
<dd>Returns the underlying Bio::Graphics::FeatureFile object</dd> 
<dt>$db = $db-&gt;db</dt> 
<dd>Returns the underlying Bio::DB::SeqFeature::Store object</dd> 
<dt>$db-&gt;add_file($file)</dt> 
<dd>Add the file to the directory. Can add files of type .fa, .gff, .gff3, .conf and .ff.</dd> 
<dt>$db-&gt;add_fh(\*FILEHANDLE [,'name'])</dt> 
<dd>Add the contents of the indicated filehandle to repository. Name is optional; if provided it will be used as the base for all files created.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Bio::Graphics::Feature, Bio::Graphics::FeatureFile</p> <h2>AUTHOR</h2>
<p>Lincoln Stein &lt;lincoln.stein@gmail.com&gt;.</p>
<p>Copyright (c) 2009 Ontario Institute for Cancer Research</p>
<p>This package and its accompanying libraries is free software; you can redistribute it and/or modify it under the terms of the GPL (either version 1, or at your option, any later version) or the Artistic License 2.0. Refer to LICENSE for the full license text. In addition, please see DISCLAIMER.txt for disclaimers of warranty.</p> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 160:</dt> 
<dd>'=item' outside of any '=over'</dd> 
<dt>Around line 272:</dt> 
<dd>=cut found outside a pod block. Skipping to next block.</dd> 
<dt>Around line 274:</dt> 
<dd>You forgot a '=back' before '=head1'</dd>
</dl>
