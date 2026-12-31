---
title: "zconfig(3)"
name: "zconfig"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zconfig/"
description: "zconfig – Class for work with config files written in rfc.zeromq.org/spec:4/ZPL."
---

<p>zconfig – Class for work with config files written in rfc.zeromq.org/spec:4/ZPL.</p> <h2>SYNOPSIS</h2>
<pre><code>//  This is a stable class, and may not change except for emergencies. It
//  is provided in stable builds.
//  This class has draft methods, which may change over time. They are not
//  in stable releases, by default. Use --enable-drafts to enable.
//
typedef int (zconfig_fct) (
    zconfig_t *self, void *arg, int level);
//  Create new config item
CZMQ_EXPORT zconfig_t *
    zconfig_new (const char *name, zconfig_t *parent);
//  Load a config tree from a specified ZPL text file; returns a zconfig_t
//  reference for the root, if the file exists and is readable. Returns NULL
//  if the file does not exist.
CZMQ_EXPORT zconfig_t *
    zconfig_load (const char *filename);
//  Equivalent to zconfig_load, taking a format string instead of a fixed
//  filename.
CZMQ_EXPORT zconfig_t *
    zconfig_loadf (const char *format, ...) CHECK_PRINTF (1);
//  Destroy a config item and all its children
CZMQ_EXPORT void
    zconfig_destroy (zconfig_t **self_p);
//  Return name of config item
CZMQ_EXPORT char *
    zconfig_name (zconfig_t *self);
//  Return value of config item
CZMQ_EXPORT char *
    zconfig_value (zconfig_t *self);
//  Insert or update configuration key with value
CZMQ_EXPORT void
    zconfig_put (zconfig_t *self, const char *path, const char *value);
//  Equivalent to zconfig_put, accepting a format specifier and variable
//  argument list, instead of a single string value.
CZMQ_EXPORT void
    zconfig_putf (zconfig_t *self, const char *path, const char *format, ...) CHECK_PRINTF (3);
//  Get value for config item into a string value; leading slash is optional
//  and ignored.
CZMQ_EXPORT char *
    zconfig_get (zconfig_t *self, const char *path, const char *default_value);
//  Set config item name, name may be NULL
CZMQ_EXPORT void
    zconfig_set_name (zconfig_t *self, const char *name);
//  Set new value for config item. The new value may be a string, a printf
//  format, or NULL. Note that if string may possibly contain '%', or if it
//  comes from an insecure source, you must use '%s' as the format, followed
//  by the string.
CZMQ_EXPORT void
    zconfig_set_value (zconfig_t *self, const char *format, ...) CHECK_PRINTF (2);
//  Find our first child, if any
CZMQ_EXPORT zconfig_t *
    zconfig_child (zconfig_t *self);
//  Find our first sibling, if any
CZMQ_EXPORT zconfig_t *
    zconfig_next (zconfig_t *self);
//  Find a config item along a path; leading slash is optional and ignored.
CZMQ_EXPORT zconfig_t *
    zconfig_locate (zconfig_t *self, const char *path);
//  Locate the last config item at a specified depth
CZMQ_EXPORT zconfig_t *
    zconfig_at_depth (zconfig_t *self, int level);
//  Execute a callback for each config item in the tree; returns zero if
//  successful, else -1.
CZMQ_EXPORT int
    zconfig_execute (zconfig_t *self, zconfig_fct handler, void *arg);
//  Add comment to config item before saving to disk. You can add as many
//  comment lines as you like. If you use a null format, all comments are
//  deleted.
CZMQ_EXPORT void
    zconfig_set_comment (zconfig_t *self, const char *format, ...) CHECK_PRINTF (2);
//  Return comments of config item, as zlist.
CZMQ_EXPORT zlist_t *
    zconfig_comments (zconfig_t *self);
//  Save a config tree to a specified ZPL text file, where a filename
//  "-" means dump to standard output.
CZMQ_EXPORT int
    zconfig_save (zconfig_t *self, const char *filename);
//  Equivalent to zconfig_save, taking a format string instead of a fixed
//  filename.
CZMQ_EXPORT int
    zconfig_savef (zconfig_t *self, const char *format, ...) CHECK_PRINTF (2);
//  Report filename used during zconfig_load, or NULL if none
CZMQ_EXPORT const char *
    zconfig_filename (zconfig_t *self);
//  Reload config tree from same file that it was previously loaded from.
//  Returns 0 if OK, -1 if there was an error (and then does not change
//  existing data).
CZMQ_EXPORT int
    zconfig_reload (zconfig_t **self_p);
//  Load a config tree from a memory chunk
CZMQ_EXPORT zconfig_t *
    zconfig_chunk_load (zchunk_t *chunk);
//  Save a config tree to a new memory chunk
CZMQ_EXPORT zchunk_t *
    zconfig_chunk_save (zconfig_t *self);
//  Load a config tree from a null-terminated string
//  Caller owns return value and must destroy it when done.
CZMQ_EXPORT zconfig_t *
    zconfig_str_load (const char *string);
//  Save a config tree to a new null terminated string
//  Caller owns return value and must destroy it when done.
CZMQ_EXPORT char *
    zconfig_str_save (zconfig_t *self);
//  Return true if a configuration tree was loaded from a file and that
//  file has changed in since the tree was loaded.
CZMQ_EXPORT bool
    zconfig_has_changed (zconfig_t *self);
//  Print the config file to open stream
CZMQ_EXPORT void
    zconfig_fprint (zconfig_t *self, FILE *file);
//  Print properties of object
CZMQ_EXPORT void
    zconfig_print (zconfig_t *self);
//  Self test of this class
CZMQ_EXPORT void
    zconfig_test (bool verbose);
#ifdef CZMQ_BUILD_DRAFT_API
//  *** Draft method, for development use, may change without warning ***
//  Create copy of zconfig, caller MUST free the value
//  Create copy of config, as new zconfig object. Returns a fresh zconfig_t
//  object. If config is null, or memory was exhausted, returns null.
//  Caller owns return value and must destroy it when done.
CZMQ_EXPORT zconfig_t *
    zconfig_dup (zconfig_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Destroy subtree (all children)
CZMQ_EXPORT void
    zconfig_remove_subtree (zconfig_t *self);
//  *** Draft method, for development use, may change without warning ***
//  Destroy node and subtree (all children)
CZMQ_EXPORT void
    zconfig_remove (zconfig_t **self_p);
#endif // CZMQ_BUILD_DRAFT_API
Please add '@interface' section in './../src/zconfig.c'.</code></pre><h2>DESCRIPTION</h2>
<p>Lets applications load, work with, and save configuration files. This implements rfc.zeromq.org/spec:4/ZPL, which is a simple structured text format for configuration files.</p>
<p>Here is an example ZPL stream and corresponding config structure:</p>
 <pre>context
    iothreads = 1
    verbose = 1      #   Ask for a trace
main
    type = zqueue    #  ZMQ_DEVICE type
    frontend
        option
            hwm = 1000
            swap = 25000000     #  25MB
        bind = 'inproc://addr1'
        bind = 'ipc://addr2'
    backend
        bind = inproc://addr3</pre>  <pre>root                    Down = child
|                     Across = next
v
context--&gt;main
|         |
|         v
|       type=queue--&gt;frontend--&gt;backend
|                      |          |
|                      |          v
|                      |        bind=inproc://addr3
|                      v
|                    option--&gt;bind=inproc://addr1--&gt;bind=ipc://addr2
|                      |
|                      v
|                    hwm=1000--&gt;swap=25000000
v
iothreads=1--&gt;verbose=false</pre> <h2>EXAMPLE</h2>
<p><b>From zconfig_test method</b>.</p>
 <pre>const char *SELFTEST_DIR_RW = &quot;src/selftest-rw&quot;;
const char *testbasedir  = &quot;.test_zconfig&quot;;
const char *testfile = &quot;test.cfg&quot;;
char *basedirpath = NULL;   // subdir in a test, under SELFTEST_DIR_RW
char *filepath = NULL;      // pathname to testfile in a test, in dirpath
basedirpath = zsys_sprintf (&quot;%s/%s&quot;, SELFTEST_DIR_RW, testbasedir);
assert (basedirpath);
filepath = zsys_sprintf (&quot;%s/%s&quot;, basedirpath, testfile);
assert (filepath);
// Make sure old aborted tests do not hinder us
zdir_t *dir = zdir_new (basedirpath, NULL);
if (dir) {
    zdir_remove (dir, true);
    zdir_destroy (&amp;dir);
}
zsys_file_delete (filepath);
zsys_dir_delete  (basedirpath);
//  Create temporary directory for test files
zsys_dir_create (basedirpath);
zconfig_t *root = zconfig_new (&quot;root&quot;, NULL);
assert (root);
zconfig_t *section, *item;
section = zconfig_new (&quot;headers&quot;, root);
assert (section);
item = zconfig_new (&quot;email&quot;, section);
assert (item);
zconfig_set_value (item, &quot;some@random.com&quot;);
item = zconfig_new (&quot;name&quot;, section);
assert (item);
zconfig_set_value (item, &quot;Justin Kayce&quot;);
zconfig_putf (root, &quot;/curve/secret-key&quot;, &quot;%s&quot;, &quot;Top Secret&quot;);
zconfig_set_comment (root, &quot;   CURVE certificate&quot;);
zconfig_set_comment (root, &quot;   -----------------&quot;);
assert (zconfig_comments (root));
zconfig_save (root, filepath);
zconfig_destroy (&amp;root);
root = zconfig_load (filepath);
if (verbose)
    zconfig_save (root, &quot;-&quot;);
assert (streq (zconfig_filename (root), filepath));
char *email = zconfig_get (root, &quot;/headers/email&quot;, NULL);
assert (email);
assert (streq (email, &quot;some@random.com&quot;));
char *passwd = zconfig_get (root, &quot;/curve/secret-key&quot;, NULL);
assert (passwd);
assert (streq (passwd, &quot;Top Secret&quot;));
zconfig_savef (root, &quot;%s/%s&quot;, basedirpath, testfile);
assert (!zconfig_has_changed (root));
int rc = zconfig_reload (&amp;root);
assert (rc == 0);
assert (!zconfig_has_changed (root));
zconfig_destroy (&amp;root);
//  Test chunk load/save
root = zconfig_new (&quot;root&quot;, NULL);
assert (root);
section = zconfig_new (&quot;section&quot;, root);
assert (section);
item = zconfig_new (&quot;value&quot;, section);
assert (item);
zconfig_set_value (item, &quot;somevalue&quot;);
zconfig_t *search = zconfig_locate (root, &quot;section/value&quot;);
assert (search == item);
zchunk_t *chunk = zconfig_chunk_save (root);
assert (strlen ((char *) zchunk_data (chunk)) == 32);
char *string = zconfig_str_save (root);
assert (string);
assert (streq (string, (char *) zchunk_data (chunk)));
freen (string);
assert (chunk);
zconfig_destroy (&amp;root);
root = zconfig_chunk_load (chunk);
assert (root);
char *value = zconfig_get (root, &quot;/section/value&quot;, NULL);
assert (value);
assert (streq (value, &quot;somevalue&quot;));
//  Test config can't be saved to a file in a path that doesn't
//  exist or isn't writable
rc = zconfig_savef (root, &quot;%s/path/that/doesnt/exist/%s&quot;, basedirpath, testfile);
assert (rc == -1);
zconfig_destroy (&amp;root);
zchunk_destroy (&amp;chunk);
// Test str_load
zconfig_t *config = zconfig_str_load (
    &quot;malamute\n&quot;
    &quot;    endpoint = ipc://@/malamute\n&quot;
    &quot;    producer = STREAM\n&quot;
    &quot;    consumer\n&quot;
    &quot;        STREAM2 = .*\n&quot;
    &quot;        STREAM3 = HAM\n&quot;
    &quot;server\n&quot;
    &quot;    verbose = true\n&quot;
    );
assert (config);
assert (streq (zconfig_get (config, &quot;malamute/endpoint&quot;, NULL), &quot;ipc://@/malamute&quot;));
assert (streq (zconfig_get (config, &quot;malamute/producer&quot;, NULL), &quot;STREAM&quot;));
assert (zconfig_locate (config, &quot;malamute/consumer&quot;));
zconfig_t *c = zconfig_child (zconfig_locate (config, &quot;malamute/consumer&quot;));
assert (c);
assert (streq (zconfig_name (c), &quot;STREAM2&quot;));
assert (streq (zconfig_value (c), &quot;.*&quot;));
c = zconfig_next (c);
assert (c);
assert (streq (zconfig_name (c), &quot;STREAM3&quot;));
assert (streq (zconfig_value (c), &quot;HAM&quot;));
c = zconfig_next (c);
assert (!c);
assert (streq (zconfig_get (config, &quot;server/verbose&quot;, NULL), &quot;true&quot;));
zconfig_t *dup = zconfig_dup (config);
assert (dup);
assert (streq (zconfig_get (dup, &quot;server/verbose&quot;, NULL), &quot;true&quot;));
zconfig_destroy (&amp;dup);
zconfig_destroy (&amp;config);
//  Test subtree removal
        {
                zconfig_t *root = zconfig_str_load (
                        &quot;context\n&quot;
                        &quot;    iothreads = 1\n&quot;
                        &quot;    verbose = 1      #   Ask for a trace\n&quot;
                        &quot;main\n&quot;
                        &quot;    type = zqueue    #  ZMQ_DEVICE type\n&quot;
                        &quot;    frontend\n&quot;
                        &quot;        option\n&quot;
                        &quot;            hwm = 1000\n&quot;
                        &quot;            swap = 25000000     #  25MB\n&quot;
                        &quot;        bind = 'inproc://addr1'\n&quot;
                        &quot;        bind = 'ipc://addr2'\n&quot;
                        &quot;    backend\n&quot;
                        &quot;        bind = inproc://addr3\n&quot;
                );
    //  no subtree
    zconfig_t *to_delete = zconfig_locate (root, &quot;context/iothreads&quot;);
    assert (to_delete);
    zconfig_remove_subtree (to_delete);
    zconfig_t *check = zconfig_locate (root, &quot;context/iothreads&quot;);
    assert (check);
    assert (streq (zconfig_value (check), &quot;1&quot;));
    check = zconfig_locate (root, &quot;context/verbose&quot;);
    assert (check);
    assert (streq (zconfig_value (check), &quot;1&quot;));
    //  existing subtree
    to_delete = zconfig_locate (root, &quot;main/frontend/option&quot;);
    assert (to_delete);
    zconfig_remove_subtree (to_delete);
    check = zconfig_locate (root, &quot;main/frontend/option/hwm&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend/option/swap&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend/option&quot;);
    assert (check);
    assert (streq (zconfig_value (check), &quot;&quot;));
    check = zconfig_next (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;bind&quot;));
    assert (streq (zconfig_value (check), &quot;inproc://addr1&quot;));
    check = zconfig_next (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;bind&quot;));
    assert (streq (zconfig_value (check), &quot;ipc://addr2&quot;));
    assert (zconfig_next (check) == NULL);
    to_delete = zconfig_locate (root, &quot;main/frontend&quot;);
    assert (to_delete);
    zconfig_remove_subtree (to_delete);
    check = zconfig_locate (root, &quot;main/frontend/option/hwm&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend/option/swap&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend/option&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend/bind&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend&quot;);
    assert (check);
    assert (streq (zconfig_value (check), &quot;&quot;));
    assert (zconfig_child (check) == NULL);
    check = zconfig_next (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;backend&quot;));
    assert (streq (zconfig_value (check), &quot;&quot;));
    to_delete = zconfig_locate (root, &quot;main&quot;);
    assert (to_delete);
    zconfig_remove_subtree (to_delete);
    check = zconfig_locate (root, &quot;main/type&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/frontend&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main/backend&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;main&quot;);
    assert (check);
    //  root
    zconfig_remove_subtree (root);
    assert (root);
    assert (zconfig_child (root) == NULL);
    check = zconfig_locate (root, &quot;main&quot;);
    assert (check == NULL);
    check = zconfig_locate (root, &quot;context&quot;);
    assert (check == NULL);
    zconfig_destroy (&amp;root);
}
//  Test node and subtree removal
        {
                zconfig_t *root = zconfig_str_load (
                        &quot;A1 = abc\n&quot;
                        &quot;    x\n&quot;
                        &quot;        1\n&quot;
                        &quot;        2\n&quot;
                        &quot;    y = 1      #   Ask for a trace\n&quot;
                        &quot;A2\n&quot;
                        &quot;    B1 = zqueue    #  ZMQ_DEVICE type\n&quot;
                        &quot;    B2\n&quot;
                        &quot;        C1\n&quot;
                        &quot;            hwm = 1000\n&quot;
                        &quot;            swap = 25000000     #  25MB\n&quot;
                        &quot;        C2 = 50\n&quot;
                        &quot;        C3\n&quot;
                        &quot;            bind = addr3\n&quot;
                        &quot;    B3\n&quot;
                        &quot;        bind = inproc://addr4\n&quot;
                        &quot;    B4 = Ignac\n&quot;
                        &quot;        z = 5\n&quot;
                        &quot;A3\n&quot;
                        &quot;A4\n&quot;
                );
    zconfig_t *to_delete = zconfig_locate (root, &quot;A2/B2/C3&quot;);
    assert (to_delete);
    zconfig_remove (&amp;to_delete);
    zconfig_t *check = zconfig_locate (root, &quot;A2/B2/C2&quot;);
    assert (check);
    assert (streq (zconfig_value (check), &quot;50&quot;));
    assert (zconfig_next (check) == NULL);
    assert (zconfig_locate (root, &quot;A2/B2/C3/bind&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A2/B2/C3&quot;) == NULL);
    to_delete = zconfig_locate (root, &quot;A2/B2&quot;);
    assert (to_delete);
    zconfig_remove (&amp;to_delete);
    check = zconfig_locate (root, &quot;A2&quot;);
    assert (check);
    check = zconfig_child (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;B1&quot;));
    assert (streq (zconfig_value (check), &quot;zqueue&quot;));
    check = zconfig_next (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;B3&quot;));
    assert (streq (zconfig_value (check), &quot;&quot;));
    assert (zconfig_locate (root, &quot;A2/B2/C1&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A2/B2/C2&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A2/B2&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A2/B4&quot;));
    to_delete = zconfig_locate (root, &quot;A2/B1&quot;);
    assert (to_delete);
    zconfig_remove (&amp;to_delete);
    check = zconfig_locate (root, &quot;A2&quot;);
    assert (check);
    check = zconfig_child (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;B3&quot;));
    assert (streq (zconfig_value (check), &quot;&quot;));
    check = zconfig_next (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;B4&quot;));
    assert (streq (zconfig_value (check), &quot;Ignac&quot;));
    assert (zconfig_next (check) == NULL);
    assert (zconfig_locate (root, &quot;A2/B1&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A2/B2&quot;) == NULL);
    to_delete = zconfig_locate (root, &quot;A2/B3&quot;);
    assert (to_delete);
    zconfig_remove (&amp;to_delete);
    check = zconfig_locate (root, &quot;A2&quot;);
    assert (check);
    check = zconfig_child (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;B4&quot;));
    assert (streq (zconfig_value (check), &quot;Ignac&quot;));
    assert (zconfig_next (check) == NULL);
    to_delete = zconfig_locate (root, &quot;A2&quot;);
    assert (to_delete);
    zconfig_remove (&amp;to_delete);
    check = zconfig_locate (root, &quot;A1&quot;);
    assert (check);
    check = zconfig_next (check);
    assert (check);
    assert (streq (zconfig_name (check), &quot;A3&quot;));
    assert (zconfig_locate (root, &quot;A2/B4&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A2&quot;) == NULL);
    to_delete = zconfig_locate (root, &quot;A1&quot;);
    assert (to_delete);
    zconfig_remove (&amp;to_delete);
    check = zconfig_child (root);
    assert (check);
    assert (streq (zconfig_name (check), &quot;A3&quot;));
    assert (zconfig_locate (root, &quot;A1/x/1&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A1/x&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A1/y&quot;) == NULL);
    assert (zconfig_locate (root, &quot;A3&quot;));
    assert (zconfig_locate (root, &quot;A4&quot;));
    //  called on root should be equivalent to zconfig_destroy (&amp;root)
    zconfig_remove (&amp;root);
}
//  Delete all test files
dir = zdir_new (basedirpath, NULL);
assert (dir);
zdir_remove (dir, true);
zdir_destroy (&amp;dir);
zstr_free (&amp;basedirpath);
zstr_free (&amp;filepath);
#if defined (__WINDOWS__)
zsys_shutdown();
#endif</pre>  <h2>AUTHORS</h2>
<p>The czmq manual was written by the authors in the AUTHORS file.</p> <h2>RESOURCES</h2>
<p>Main web site: <b></b></p>
<p>Report bugs to the email &lt;<b>zeromq-dev@lists.zeromq.org</b>[1]&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) the Contributors as noted in the AUTHORS file. This file is part of CZMQ, the high-level C binding for 0MQ: http://czmq.zeromq.org. This Source Code Form is subject to the terms of the Mozilla Public License, v. 2.0. If a copy of the MPL was not distributed with this file, You can obtain one at http://mozilla.org/MPL/2.0/. LICENSE included with the czmq distribution.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>zeromq-dev@lists.zeromq.org</dd>
</dl>
<p>mailto:zeromq-dev@lists.zeromq.org</p>
