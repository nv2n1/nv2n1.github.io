---

title: "bloom(1)"
name: "bloom"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bloom/"
description: "bloom – utility to work with Bloom filters"
---

<p><b>bloom </b>- utility to work with Bloom filters <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>bloom [global options] command [command options] [arguments...]</code></pre><h2>DESCRIPTION</h2>
<p>This is the main tool to interact with Bloom filters, e.g. to create, fill and query them.</p> <h2>BASIC USAGE</h2>
<p>To create a new Bloom filter with a desired capacity and false positive probability, you can use `create`:</p>

<pre>    #will create a gzipped Bloom filter with 100.000 capacity and a 0.1 % false positive probability
    bloom --gzip create -p 0.001 -n 100000 test.bloom.gz
</pre><p>To insert values, you can use the insert <i>command</i> and pipe some input to it (each line will be treated as one value):</p>
<pre>    cat values | bloom --gzip insert test.bloom.gz
</pre><p>You can also interactively add values to the filter by specifying the <b>--interactive</b> option:</p>
<pre>    bloom --gzip --interactive insert test.bloom.gz
</pre><p>To check if a given value or a list of values is in the filter, you can use `check`:</p>
<pre>    cat values | bloom --gzip check test.bloom.gz
</pre><p>This will return a list of all values in the filter.</p><h2>ADVANCED USAGE</h2>
<p>Sometimes it is useful to attach additional information to a string that we want to check against the Bloom filter, such as a timestamp or the original line content. To make passing along this additional information easier within a shell context, the Bloom tool provides an option for splitting the input string by a given delimiter and checking the filter against the resulting field values.</p>

<pre>    # will check the Bloom filter for the values foo, bar and baz
    cat &quot;foo,bar,baz&quot; | bloom -s filter.bloom
    # uses a different delimiter (--magic-delimiter--)
    cat &quot;foo--ac5ba--bar--ac5ba--baz&quot; | bloom  -d &quot;--ac5ba--&quot; -s filter.bloom
    # will check the Bloom filter against the second field value only
    cat &quot;foo,bar,baz&quot; | bloom -f 1 -s filter.bloom
    # will check the Bloom filter against the second and third field values only
    cat &quot;foo,bar,baz&quot; | bloom -f 1,2 -s filter.bloom
    # will print one line for each field value that matched against the filter
    cat &quot;foo,bar,baz&quot; | bloom -e -s filter.bloom
    # will print the last field value for each line whose fields matched against the filter
    cat &quot;foo,bar,baz&quot; | bloom -e -s --pf -1 filter.bloom
</pre><p>This functionality is especially handy when using CSV data, as it allows you to filter CSV rows by checking individual columns against the filter without having to use external tools to split and reassemble the lines.</p><h2>COMMANDS</h2>
<dl> 
<dt><b>* create</b></dt> 
<dd>Create a new Bloom filter and store it in the given file.</dd> 
<dt><b>* insert</b></dt> 
<dd>Inserts new values into an existing Bloom filter.</dd> 
<dt><b>* join, merge</b></dt> 
<dd>Joins two Bloom filters into one.</dd> 
<dt><b>* check</b></dt> 
<dd>Checks values against an existing Bloom filter.</dd> 
<dt><b>* set-data</b></dt> 
<dd>Sets the data associated with the Bloom filter.</dd> 
<dt><b>* get-data</b></dt> 
<dd>Prints the data associated with the Bloom filter.</dd> 
<dt><b>* show</b></dt> 
<dd>Shows various details about a given Bloom filter.</dd> 
<dt><b>* help</b></dt> 
<dd>Shows a list of commands or help for one <i>command</i></dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--gzip</b>, <b>--gz</b></b></dt> 
<dd>compress <b>bloom</b> file with gzip</dd> 
<dt><b><b>--interactive</b>, <b>-i</b></b></dt> 
<dd>interactively add values to the filter</dd> 
<dt><b><b>--split</b>, <b>-s</b></b></dt> 
<dd>split the input string</dd> 
<dt><b><b>--each</b>, <b>-e</b></b></dt> 
<dd>print each match of a split string individually</dd> 
<dt><b><b>--delimiter</b> value, <b>-d</b> value</b></dt> 
<dd>delimiter to use for splitting (default: &quot;,&quot;)</dd> 
<dt><b><b>--fields</b> value, <b>-f</b> value</b></dt> 
<dd>fields of split output to use in filter (a single number or a comma-separated list of numbers, zero-indexed)</dd> 
<dt><b><b>--print-fields</b> value, <b>--pf</b> value</b></dt> 
<dd>fields of split output to print for a successful match (a single number or a comma-separated list of numbers, zero-indexed).</dd> 
<dt><b><b>--help</b>, <b>-h</b></b></dt> 
<dd>show help</dd> 
<dt><b><b>--version</b>, <b>-v</b></b></dt> 
<dd>print the version</dd>
</dl>
