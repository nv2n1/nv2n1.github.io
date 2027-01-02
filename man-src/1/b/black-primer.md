---
title: "black-primer(1)"
name: "black-primer"
section: "1"
letter: "b"
url: "/docs/linux/man/1-black-primer/"
description: "black-primer – CI tool to check a number of projects in parallel using black"
---

<p>black-primer - CI tool to check a number of projects in parallel using black</p> <h2>Description</h2>
<p><b>black-primer</b> is a tool built for CI (and humans) to have <b>black</b> <b>--check</b> a number of Git accessible projects in parallel. Projects are configured in <b>primer.json</b></p> <h2>Run flow</h2> <ul> <li>Ensure we have <b>black</b> + <b>git</b> installed</li> <li>Load projects from <b>primer.json</b></li> <li>Run projects in parallel with <b>--worker</b> workers (defaults to CPU count / 2)</li>
</ul> <ul> <li>Checkout projects</li> <li>Run black and record result</li> <li>Clean up repository checkout _(can optionally be disabled via <b>--keep</b>)</li>
</ul>
<ul> <li>Display results summary to screen</li> <li>Default to cleaning up <b>--work-dir</b> (which defaults to tempfile schematics)</li> <li>Return - 0 for successful run - &lt; 0 for environment / internal error - &gt; 0 for each project with an error</li>
</ul><h2>Speed up runs</h2>
<p>If you're running locally yourself to test black on lots of code try:</p> <dl> 
<dt>•</dt> 
<dd>Using <b>-k</b> / <b>--keep</b> + <b>-w</b> / <b>--work-dir</b> so you don't have to re-checkout the repo each run</dd>
</dl><h2>CLI arguments</h2> 
<pre>Usage: black-primer [OPTIONS]
 primer - prime projects for blackening...
Options:
 -c, --config PATH      JSON config file path  [default: /Users/cooper/repos/
                        black/src/black_primer/primer.json]
 --debug                Turn on debug logging  [default: False]
 -k, --keep             Keep workdir + repos post run  [default: False]
 -L, --long-checkouts   Pull big projects to test  [default: False]
 -R, --rebase           Rebase project if already checked out  [default:
                        False]
 -w, --workdir PATH     Directory path for repo checkouts  [default: /var/fol
                        ders/tc/hbwxh76j1hn6gqjd2n2sjn4j9k1glp/T/primer.20200
                        517125229]
 -W, --workers INTEGER  Number of parallel worker coroutines  [default: 2]
 -h, --help             Show this message and exit.
</pre>
<p>## Primer config file</p>
<p>The config file is in JSON format. Its main element is the <i>&quot;projects&quot;</i> dictionary and each parameter is explained below:</p> 
<pre>{
 &quot;projects&quot;: {
   &quot;00_Example&quot;: {
     &quot;cli_arguments&quot;: &quot;List of extra CLI arguments to pass Black for this project&quot;,
     &quot;expect_formatting_changes&quot;: &quot;Boolean to indicate that the version of Black is expected to cause changes&quot;,
     &quot;git_clone_url&quot;: &quot;URL you would pass `git clone` to check out this repo&quot;,
     &quot;long_checkout&quot;: &quot;Boolean to have repo skipped by default unless `--long-checkouts` is specified&quot;,
     &quot;py_versions&quot;: &quot;List of major Python versions to run this project with - all will do as you'd expect - run on ALL versions&quot;
   },
   &quot;aioexabgp&quot;: {
     &quot;cli_arguments&quot;: [],
     &quot;expect_formatting_changes&quot;: true,
     &quot;git_clone_url&quot;: &quot;https://github.com/cooperlees/aioexabgp.git&quot;,
     &quot;long_checkout&quot;: false,
     &quot;py_versions&quot;: [&quot;all&quot;, &quot;3.8&quot;]
   }
 }
}
</pre>
<p>An example primer config file is used by Black [here](&lt;https://github.com/psf/black/blob/master/src/black_primer/primer.json&gt;)</p> <h2>Example run</h2> 
<pre>cooper-mbp:black cooper$ ~/venvs/b/bin/black-primer
[2020-05-17 13:06:40,830] INFO: 4 projects to run Black over (lib.py:270)
[2020-05-17 13:06:44,215] INFO: Analyzing results (lib.py:285)
-- primer results 📊 --
3 / 4 succeeded (75.0%) ✅
1 / 4 FAILED (25.0%) 💩
 - 0 projects disabled by config
 - 0 projects skipped due to Python version
 - 0 skipped due to long checkout
Failed projects:
## flake8-bugbear:
 - Returned 1
 - stdout:
--- tests/b303_b304.py      2020-05-17 20:04:09.991227 +0000
+++ tests/b303_b304.py      2020-05-17 20:06:42.753851 +0000
@@ -26,11 +26,11 @@
     maxint = 5  # this is okay
     # the following should not crash
     (a, b, c) = list(range(3))
     # it is different than this
     a, b, c = list(range(3))
-    a, b, c, = list(range(3))
+    a, b, c = list(range(3))
     # and different than this
     (a, b), c = list(range(3))
     a, *b, c = [1, 2, 3, 4, 5]
     b[1:3] = [0, 0]
would reformat tests/b303_b304.py
Oh no! 💥 💔 💥
1 file would be reformatted, 22 files would be left unchanged.
</pre>
<h2>Copyright</h2>
<p>2018 Łukasz Langa</p>
