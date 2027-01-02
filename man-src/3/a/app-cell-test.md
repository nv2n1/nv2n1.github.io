---
title: "App::CELL::Test(3)"
name: "app-cell-test"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-cell-test/"
description: "App::CELL::Test – functions for unit testing"
---

<p>App::CELL::Test – functions for unit testing</p> <h2>SYNOPSIS</h2>
<pre><code>    use App::CELL::Test;
    App::CELL::Test::cleartmpdir();
    my $tmpdir = App::CELL::Test::mktmpdir();
    App::CELL::Test::touch_files( $tmpdir, 'foo', 'bar', 'baz' );
    my $booltrue = App::CELL::Test::cmp_arrays(
        [ 0, 1, 2 ], [ 0, 1, 2 ]
    );
    my $boolfalse = App::CELL::Test::cmp_arrays(
        [ 0, 1, 2 ], [ 'foo', 'bar', 'baz' ]
    );</code></pre><h2>DESCRIPTION</h2>
<p>The &quot;App::CELL::Test&quot; module provides a number of special-purpose functions for use in CELL's test suite.</p> <h2>EXPORTS</h2>
<p>This module exports the following routines: <br/> cleartmpdir <br/> cmp_arrays <br/> mktmpdir <br/> populate_file <br/> touch_files</p>  <h2>FUNCTIONS</h2> <h3>mktmpdir</h3>
<p>Creates the App::CELL testing directory in a temporary directory (obtained using File::Temp) and returns the path to this directory in the payload of a status object.</p> <h3>cleartmpdir</h3>
<p>DESTROYs the temporary directory object (see File::Temp).</p>
<p><i>_touch</i></p>
<p>Touch a file</p> <h3>touch_files</h3>
<p>&quot;Touch&quot; some files. Takes: directory path and list of files to &quot;touch&quot; in that directory. Returns number of files successfully touched.</p> <h3>populate_file</h3>
<p>Takes filename (full path) and contents (as a string, potentially containing newlines) to write to it. If the file exists, it is first unlinked. Then the routine creates the file and populates it with the contents. Returns true if something was written, or false if not.</p> <h3>cmp_arrays</h3>
<p>Compare two arrays of unique elements, order doesn't matter. Takes: two array references Returns: true (they have the same elements) or false (they differ).</p>
