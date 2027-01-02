---
title: "mtbl_fileset(3)"
name: "mtbl_fileset"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mtbl_fileset/"
description: "mtbl_fileset – automatic multiple MTBL data file merger"
---

<p>mtbl_fileset – automatic multiple MTBL data file merger</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;mtbl.h&gt;</code></pre><p>Fileset objects:</p><pre><code>struct mtbl_fileset *
mtbl_fileset_init(const char *fname, const struct mtbl_fileset_options *fopt);
struct mtbl_fileset *
mtbl_fileset_dup(struct mtbl_fileset *orig, const struct mtbl_fileset_options *fopt);
void
mtbl_fileset_destroy(struct mtbl_fileset **f);
void
mtbl_fileset_reload(struct mtbl_fileset *f);
void
mtbl_fileset_reload_now(struct mtbl_fileset *f);
const struct mtbl_source *
mtbl_fileset_source(struct mtbl_fileset *f);
void
mtbl_fileset_partition(struct mtbl_fileset *f,
                mtbl_filename_filter_func cb,
                void *clos,
                struct mtbl_merger **m1,
                struct mtbl_merger **m2);</code></pre><p>Fileset options:</p><pre><code>struct mtbl_fileset_options *
mtbl_fileset_options_init(void);
void
mtbl_fileset_options_destroy(struct mtbl_fileset_options **fopt);
void
mtbl_fileset_options_set_merge_func(
        struct mtbl_fileset_options *fopt,
        mtbl_merge_func fp,
        void *clos);
void
mtbl_fileset_options_set_dupsort_func(
        struct mtbl_fileset_options *fopt,
        mtbl_dupsort_func fp,
        void *clos);
void
mtbl_fileset_options_set_filename_filter_func(
        struct mtbl_fileset_options *fopt,
        mtbl_filename_filter_func fp,
        void *clos);
void
mtbl_fileset_options_set_reader_filter_func(
        struct mtbl_fileset_options *fopt,
        mtbl_reader_filter_func fp,
        void *clos);
void
mtbl_fileset_options_set_reload_interval(
        struct mtbl_fileset_options *fopt,
        uint32_t reload_interval);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mtbl_fileset</b> is a convenience interface for automatically maintaining a merged view of a set of MTBL data files. The merged entries may be consumed via the <b>mtbl_source</b>(3) and <b>mtbl_iter</b>(3) interfaces.</p>
<p><b>mtbl_fileset</b> objects are initialized from a &quot;setfile&quot;, which specifies a list of filenames of MTBL data files, one per line. For each filename, if it is not an absolute path, then the directory name of the fileset file’s pathname is prepended to it. Examples: If the setfile path is &quot;/export/dnstable/mtbl/dns.fileset&quot;, and a line in it is of the form &quot;dns.2017.Y.mtbl&quot; then <b>dnstable</b> will try to open &quot;/export/dnstable/mtbl/dns.2017.Y.mtbl&quot;. If the setfile path is &quot;/export/dnstable/mtbl/dns.fileset&quot;, and a line in it is of the form &quot;/tmp/dns.2017.Y.mtbl&quot; then <b>dnstable</b> will try to open &quot;/tmp/dns.2017.Y.mtbl&quot;.</p>
<p>Internally, an <b>mtbl_reader</b> object is initialized from each filename and added to an <b>mtbl_merger</b> object. The setfile is watched for changes and the addition or removal of filenames from the setfile will result in the corresponding addition or removal of <b>mtbl_reader</b> objects.</p>
<p>Because the MTBL format does not allow duplicate keys, the caller must provide a function which will accept a key and two conflicting values for that key and return a replacement value. This function may be called multiple times for the same key if the same key is inserted more than twice. See <b>mtbl_merger</b>(3) for further details about the merge function.</p>
<p><b>mtbl_fileset</b> objects are created with the <b>mtbl_fileset_init</b>() function, which requires the path to a &quot;setfile&quot;, <i>fname</i>, and a non-NULL <i>fopt</i> argument which has been configured with a merge function <i>fp</i>. <b>mtbl_fileset_source</b>() should then be called in order to consume output via the <b>mtbl_source</b>(3) interface.</p>
<p>The <b>mtbl_fileset_dup</b>() function, which requires a <b>mtbl_fileset</b> object and a non-NULL <b>opt</b> argument, creates a duplicate <b>mtbl_fileset</b> object that shares the underlying fileset, but with different fileset options, as specified.</p>
<p>Accesses via the <b>mtbl_source</b>(3) interface will implicitly check for updates to the setfile. However, it may be necessary to explicitly call the <b>mtbl_fileset_reload</b>() function in order to check for updates, especially if files are being removed from the setfile and the <b>mtbl_source</b> is infrequently accessed.</p>
<p>The <b>mtbl_fileset_reload</b>() function avoids checking for updates more frequently than every <i>reload_interval</i> seconds. If <b>reload_interval</b> is set to <b>MTBL_FILESET_RELOAD_INTERVAL_NEVER</b>, then <b>mtbl_fileset_reload</b>() function will only load the fileset once. The <b>mtbl_fileset_reload_now</b>() function can be called to bypass the <i>reload_interval</i> check.</p>
<p>The <b>mtbl_fileset_partition</b>() function yields two <b>struct mtbl_merger</b> objects that are split based on the output of a callback. The caller is responsible for calling <b>mtbl_merger_destroy</b>() on each of these mergers. Calls to <b>mtbl_source_*</b>() on the fileset’s source object, and calls to <b>mtbl_fileset_reload</b>() and <b>mtbl_fileset_reload_now</b>(), including those implicitly performed by operations on the fileset source, may leave these mergers in an inconsistent state. For this reason, <b>mtbl_fileset_partition</b>() use is deprecated in favor of <b>mtbl_fileset_dup</b>() with the <b>fname_filter_func</b> option set.</p> <h3>Fileset options</h3>
<p><b>merge_func</b> <br/>
</p> <p>See <b>mtbl_merger</b>(3). An <b>mtbl_merger</b> object is used internally for the external sort.</p> <p><b>dupsort_func</b> <br/>
</p> <p>See <b>mtbl_merger</b>(3). Used to sort the entries with duplicate keys during the merge process based on their data.</p> <p><b>fname_filter_func</b> <br/>
</p> <p>Used to filter specific files by name from a fileset. If the function returns <b>false</b>, the file’s data will not be included in the results returned by any iterators on the fileset.</p> <p><b>reader_filter_func</b> <br/>
</p> <p>Used to filter specific readers from a fileset. If the function returns <b>false</b>, the reader’s data will not be included in the results returned by any iterators on the fileset.</p> <p><b>reload_interval</b> <br/>
</p> <p>Specifies the interval between checks for updates to the setfile, in seconds. Defaults to 60 seconds. <b>MTBL_FILESET_RELOAD_INTERVAL_NEVER</b> is a special value that indicates to never reload the fileset.</p>
