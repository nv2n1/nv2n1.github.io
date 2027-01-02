---
title: "Plucene::TestCase(3)"
name: "plucene-testcase"
section: "3"
letter: "p"
url: "/docs/linux/man/3-plucene-testcase/"
description: "Plucene::TestCase – Handy functions when testing Plucene"
---

<p>Plucene::TestCase – Handy functions when testing Plucene</p> <h2>SYNOPSIS</h2>
<pre><code>        use Test::More tests =&gt; 10;
        use Plucene::TestCase;
        new_index {
                add_document( foo =&gt; "bar" );
        };
        re_index {
                add_document( foo =&gt; "baz" );
        }
        with_reader {
                $READER-&gt;whatever;
        }
        my $hits = search("foo:ba*");</code></pre><h2>EXPORTS</h2>
<dl> 
<dt>$DIR</dt> 
<dd>A directory which is created for the purposes of this test, in which the index will be placed. It will normally be cleaned up at the end of the test, unless $Plucene::TestCase::DEBUG is set to allow you to peruse the entrails.</dd> 
<dt>$WRITER</dt> 
<dd>A variable holding the current &quot;Index::Writer&quot; object, if there is one.</dd> 
<dt>$READER</dt> 
<dd>A variable holding the current &quot;Index::Reader&quot; object, if there is one.</dd> 
<dt>$ANALYZER</dt> 
<dd>A variable holding the class name of the desired &quot;Analysis::Analyzer&quot; class.</dd> 
<dt>new_index BLOCK (Analyzer)</dt> 
<dd>Create a new index, and do the following stuff in the block before closing the index writer. $WRITER is set for the duration of the block. <p>The optional parameter should be the class name of the analyzer to use; if not specified, the value from $ANALYZER, which in turn defaults to &quot;Plucene::Analysis::SimpleAnalyzer&quot;, will be used.</p> </dd> 
<dt>re_index BLOCK (Analyzer)</dt> 
<dd>Same as &quot;new_index&quot;, but doesn't create a new index, rather re-uses an old one.</dd> 
<dt>add_document( field1 =&gt; value1, ...)</dt> 
<dd>Add a new document to the index, with the given fields and values</dd> 
<dt>with_reader BLOCK</dt> 
<dd>Opens an index reader in $READER and runs the block.</dd> 
<dt>search</dt> 
<dd>Searches for the query given. If any fields are not specified, they will be assumed to be the default &quot;text&quot;. Returns a &quot;Plucene::Search::Hits&quot; object. The value of $ANALYZER will be used to construct an analyzer for the query string.</dd>
</dl> <h2>POD ERRORS</h2>
<p>Hey! <b>The above document had some coding errors, which are explained below:</b></p>
<dl> 
<dt>Around line 49:</dt> 
<dd>=over without closing =back</dd>
</dl>
