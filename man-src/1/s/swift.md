---

title: "swift(1)"
name: "swift"
section: "1"
letter: "s"
url: "/docs/linux/man/1-swift/"
description: "swift – OpenStack Swift client tool"
---

<p><b>swift</b> - OpenStack Swift client tool</p>
 <h2>SYNOPSIS</h2>
<pre><code>swift [options] &lt;command&gt; [args]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>swift</b> tool is a command line utility for communicating with an OpenStack Object Storage (Swift) environment. It allows one to perform several types of operations.</p>
 <h2>COMMANDS</h2>
<p><b>stat</b> [<i>command-options</i>] [<i>container</i>] [<i>object</i>]</p>
<p>Displays information for the account, container, or object depending on the args given (if any). In verbose mode, the Storage URL and the authentication token are displayed as well. Option --lh reports sizes in human readable format similar to ls -lh.</p>
<p><b>list</b> [<i>command-options</i>] [<i>container</i>]</p>
<p>Lists the containers for the account or the objects for a container. The -p &lt;prefix&gt; or --prefix &lt;prefix&gt; is an option that will only list items beginning with that prefix. The -d &lt;delim&gt; or --delimiter &lt;delim&gt; is option (for container listings only) that will roll up items with the given delimiter (see OpenStack Swift general documentation for what this means).</p><p>The -l or --long and --lh options provide more detail, similar to ls -l and ls -lh, the latter providing sizes in human readable format (eg 3K, 12M, etc). These latter 2 switches use more overhead to get those details, which is directly proportional to the number of container or objects being listed. With the -t or --total option they only report totals.</p> <p><b>upload</b> [<i>command-options</i>] container file_or_directory [<i>file_or_directory</i>] [...]</p>
<p>Uploads to the given container the files and directories specified by the remaining args. The -c or --changed is an option that will only upload files that have changed since the last upload. The --object-name &lt;object-name&gt; is an option that will upload file and name object to &lt;object-name&gt; or upload dir and use &lt;object-name&gt; as object prefix. If the file name is &quot;-&quot;, reads the content from standard input. In this case, --object-name is required and no other files may be given. The -S &lt;size&gt; or --segment-size &lt;size&gt; and --leave-segments and others are options as well (see swift upload --help for more).</p>
<p><b>post</b> [<i>command-options</i>] [<i>container</i>] [<i>object</i>]</p>
<p>Updates meta information for the account, container, or object depending on the args given. If the container is not found, it will be created automatically; but this is not true for accounts and objects. Containers also allow the -r (or --read-acl) and -w (or --write-acl) options. The -m or --meta option is allowed on all and used to define the user meta data items to set in the form Name:Value. This option can be repeated. For more details and options see swift post --help. <b>Example</b>: post -m Color:Blue -m Size:Large</p>
<p><b>copy</b> [<i>command-options</i>] <i>container</i> <i>object</i></p>
<p>Copies an object to a new destination or adds user metadata to the object (current user metadata will be preserved, in contrast with the post command) depending on the args given. The --destination option sets the destination in the form /container/object. If not set, the object will be copied onto itself which is useful for adding metadata. The -M or --fresh-metadata option copies the object without the existing user metadata. The -m or --meta option is always allowed and is used to define the user metadata items to set in the form Name:Value (this option can be repeated). For more details and options see swift copy --help.</p>
<p><b>download</b> [<i>command-options</i>] [<i>container</i>] [<i>object</i>] [<i>object</i>] [...]</p>
<p>Downloads everything in the account (with --all), or everything in a container, or a list of objects depending on the args given. For a single object download, you may use the -o [--output] &lt;filename&gt; option to redirect the output to a specific file or if &quot;-&quot; then just redirect to stdout or with --no-download actually not to write anything to disk. The --ignore-checksum is an option that turns off checksum validation. You can specify optional headers with the repeatable cURL-like option -H [--header]. For more details and options see swift download --help. The --ignore-mtime option ignores the x-object-meta-mtime metadata entry on the object (if present) and instead creates the downloaded files with fresh atime and mtime values.</p>
<p><b>delete</b> [<i>command-options</i>] [<i>container</i>] [<i>object</i>] [<i>object</i>] [...]</p>
<p>Deletes everything in the account (with --all), or everything in a container, or all objects in a container that start with a given string (given by --prefix), or a list of objects depending on the args given. Segments of manifest objects will be deleted as well, unless you specify the --leave-segments option. For more details and options see swift delete --help.</p>
<p><b>capabilities</b> [<i>command-options</i>] [<i>proxy-url</i>]</p>
<p>Displays cluster capabilities. If the proxy-url option is not provided the storage-url retrieved after authentication is used as proxy-url.</p><p>By default, the output includes the list of the activated Swift middlewares as well as relevant options for each one. Additionally the command displays relevant options for the Swift core.</p>
<p>The --json option will print a json representation of the cluster capabilities. This is typically more suitable for consumption by other programs, such as jq.</p>
<p><b>Example</b>: capabilities https://swift.example.com <br/> capabilities --json</p> <p><b>tempurl</b> [<i>command-option</i>] <i>method</i> <i>time</i> <i>path</i> <i>key</i></p>
<p>Generates a temporary URL allowing unauthenticated access to the Swift object at the given path, using the given HTTP method, for the given time, using the given TempURL key.</p><p>The time can be specified either as an integer denoting the amount of seconds the temporary URL is valid, or as an ISO 8601 timestamp in one of following formats: Complete date: YYYY-MM-DD (eg 1997-07-16), complete date plus hours, minutes and seconds: YYYY-MM-DDThh:mm:ss (eg 1997-07-16T19:20:30) or complete date plus hours, minutes and seconds with UTC designator: YYYY-MM-DDThh:mm:ssZ (eg 1997-07-16T19:20:30Z). Be aware that if you do not use the latter format, the timestamp is generated using your locale timezone. If the first format is used, the time part used will equal to 00:00:00.</p>
<p>With the --prefix-based option a prefix-based URL is generated.</p>
<p>The option --iso8601 provides ISO 8601 UTC timestamps instead of Unix timestamps inside the generated URL.</p>
<p>If optional --absolute argument is provided and the time argument is specified in seconds, the seconds are interpreted as a Unix timestamp at which the URL should expire.</p>
<p><b>Example</b>: tempurl GET $(date -d &quot;Jan 1 2016&quot; +%s) /v1/AUTH_foo/bar_container/quux.md my_secret_tempurl_key --absolute</p>
 <p><b>auth</b></p>
<p>Display auth related authentication variables in shell friendly format. For examples see swift auth --help.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>--version Show program's version number and exit</dt> 
 
<dt>-h, --help Show this (or any subcommand if after command) help message and exit</dt> 
 
<dt>-v, --verbose Print more info</dt> 
 
<dt>-q, --quiet Suppress status output</dt> 
 
<dt>-A AUTH, --auth=AUTH URL for obtaining an auth token </dt> 
 
<dt>-U USER, --user=USER User name for obtaining an auth token</dt> 
 
<dt>-V 1|2, --auth-version=VERSION Authentication protocol version</dt> 
 
<dt>-K KEY, --key=KEY Key for obtaining an auth token</dt> 
 
<dt>--os-storage-url=URL Use this instead of URL returned from auth</dt> 
 
<dt>--os-help Show all OpenStack authentication options</dt> 

</dl>
<p>For more options see swift --help and swift --os-help.</p>

 <h2>EXAMPLE</h2>
<p>swift -A https://127.0.0.1:443/auth/v1.0 -U swiftops:swiftops -K swiftops stat</p>
 <dl> 
<dt> Account: AUTH_43b42dae-dc0b-4a4b-ac55-97de614d6e6e</dt> 
 
<dt>Containers: 1</dt> 
 
<dt> Objects: 1</dt> 
 
<dt> Bytes: 1124</dt> 
 
<dt>Accept-Ranges: bytes</dt> 
 
<dt>X-Trans-Id: txb21186a9eef64ed295a1e95896a0fc72</dt> 

</dl> 
 <h2>DOCUMENTATION</h2>
<p>More in depth documentation about OpenStack Swift as a whole can be found at <b>https://docs.openstack.org/swift/latest/</b></p>
