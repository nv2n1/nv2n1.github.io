---
title: "Test::StagedFileProducer(3)"
name: "test-stagedfileproducer"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test-stagedfileproducer/"
description: "Test::StagedFileProducer – mtime-based file production engine"
---

<p>Test::StagedFileProducer -- mtime-based file production engine</p> <h2>SYNOPSIS</h2>
<pre><code>  use Test::StagedFileProducer;
  my $wherever = '/your/test/directory';
  my $producer = Test::StagedFileProducer-&gt;new(path =&gt; $wherever);
  $producer-&gt;exclude("$wherever/log", "$wherever/build-stamp");
  my $output = "$wherever/file.out";
  $producer-&gt;add_stage(
        products =&gt; [$output],
        build =&gt;sub {
            print encode_utf8("Building $output.\n");
        },
        skip =&gt;sub {
            print encode_utf8("Skipping $output.\n");
        }
  );
  $producer-&gt;run(minimum_epoch =&gt; time, verbose =&gt; 1);</code></pre><h2>DESCRIPTION</h2>
<p>Provides a way to define and stack file production stages that all depend on subsets of the same group of files.</p>
<p>After the stages are defined, the processing engine takes an inventory of all files in a target directory. It excludes some files, like logs, that should not be considered.</p>
<p>Each stage adds its own products to the list of files to be excluded before deciding whether to produce them. The decision is based on relative file modification times, in addition to a systemic rebuilding threshold. Before rebuilding, each stage asks a lower stage to make the same determination.</p>
<p>The result is an engine with file production stages that depend on successively larger sets of files.</p> <h2>FUNCTIONS</h2>
<dl> 
<dt>new(path =&gt; PATH)</dt> 
<dd>Create a new instance focused on files in directory PATH.</dd> 
<dt>exclude(LIST)</dt> 
<dd>Excludes all absolute paths in LIST from all mtime comparisons. This is especially useful for logs. Calls to Path::Tiny-&gt;realpath are made to ensure the elements are canonical and have a chance of matching something returned by File::Find::Rule.</dd> 
<dt>add_stage(HASH)</dt> 
<dd>Add a stage defined by HASH to the processing engine for processing after stages previously added. HASH can define the following keys: <p>$HASH{products} =&gt; LIST; a list of full-path filenames to be produced.</p> <p>$HASH{minimum_epoch} =&gt; EPOCH; an integer threshold for maximum age</p> <p>$HASH{build} =&gt; SUB; a sub executed when production is required.</p> <p>$HASH{skip} =&gt; SUB; a sub executed when production is not required.</p> </dd> 
<dt>run(PARAMETERS)</dt> 
<dd>Runs the defined engine using the given parameters, which are arranged in a matching list suitable for assignment to a hash. The following two parameters are currently available: <p>minimum_epoch =&gt; EPOCH; a systemic threshold, in epochs, below which rebuilding is mandatory for any product.</p> <p>verbose =&gt; BOOLEAN; an option to enable more verbose reporting</p> </dd> 
<dt>_process_remaining_stages(LIST)</dt> 
<dd>An internal subroutine that is used recursively to execute the stages. The list passed describes the list of files to be excluded from subsequent mtime calculations. <p>Please note that the bulk of the execution takes place after calling the next lower stage. That is to ensure that any lower build targets (or products, in our parlance) are met before the present stage attempts to do its job.</p> </dd>
</dl>
