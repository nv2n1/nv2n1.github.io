---
title: "gnunet-publish(1)"
name: "gnunet-publish"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gnunet-publish/"
description: "gnunet-publish – a command line interface for publishing new content into GNUnet"
---

<p><code>gnunet-publish</code> – a command line interface for publishing new content into GNUnet</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>gnunet-publish</code></td> <td>[<code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var>] [<code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var>] [<code>-D</code> | <code>--disable-extractor</code>] [<code>-E</code> | <code>--enable-creation-time</code>] [<code>-e</code> | <code>--extract</code>] [<code>-h</code> | <code>--help</code>] [<code>-k</code> <var>KEYWORD</var> | <code>--key=</code><var>KEYWORD</var>] [<code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var>] [<code>-m</code> <var>TYPE:VALUE</var> | <code>--meta=</code><var>TYPE:VALUE</var>] [<code>-n</code> | <code>--noindex</code>] [<code>-N</code> <var>ID</var> | <code>--next=</code><var>ID</var>] [<code>-p</code> <var>PRIORITY</var> | <code>--prio=</code><var>PRIORITY</var>] [<code>-P</code> <var>NAME</var> | <code>--pseudonym=</code><var>NAME</var>] [<code>-r</code> <var>LEVEL</var> | <code>--replication=</code><var>LEVEL</var>] [<code>-s</code> | <code>--simulate-only</code>] [<code>-t</code> <var>ID</var> | <code>--this=</code><var>ID</var>] [<code>-u</code> <var>URI</var> | <code>--uri=</code><var>URI</var>] [<code>-v</code> | <code>--version</code>] [<code>-V</code> | <code>--verbose</code>] ⟨<var>FILENAME</var>⟩</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>In order to share files with other GNUnet users, the files must first be made available to GNUnet. GNUnet does not automatically share all files from a certain directory (however, you can do this with gnunet-auto-share(1)). In fact, even files that are downloaded are not automatically shared.</p>
<p>In order to start sharing files, the files must be added either using gnunet-publish or a graphical interface such as gnunet-fs-gtk(1). The command line tool gnunet-publish is more useful if many files are supposed to be added. gnunet-publish can automatically publish batches of files, recursively publish directories, create directories that can be browsed within GNUnet and publish file lists in a namespace. When run on a directory, gnunet-publish will always recursively publish all of the files in the directory.</p>
<p>gnunet-publish can automatically extract keywords from the files that are shared. Users that want to download files from GNUnet use keywords to search for the appropriate content. You can disable keyword extraction with the <code>-D</code> option. You can manually add keywords using the <code>-k</code> option. The keywords are case-sensitive.</p>
<p>In addition to searching for files by keyword, GNUnet allows organizing files into directories. With directories, the user only needs to find the directory in order to be able to download any of the files listed in the directory. Directories can contain pointers to other directories.</p>
<p>With gnunet-publish, it is easy to create new directories simultaneously when adding the files. Simply pass the name of a directory instead of a file.</p>
<p>Since keywords can be spammed (any user can add any content under any keyword), GNUnet supports namespaces. A namespace is a subset of the searchspace into which only the holder of a certain pseudonym can add content. Any GNUnet user can create any number of pseudonyms using gnunet-pseudonym(1). Pseudonyms are stored in the user's GNUnet directory. While pseudonyms are locally identified with an arbitrary string that the user selects when the pseudonym is created, the namespace is globally known only under the hash of the public key of the pseudonym. Since only the owner of the pseudonym can add content to the namespace, it is impossible for other users to pollute the namespace. gnunet-publish automatically publishes the top-directory (or the only file if only one file is specified) into the namespace if a pseudonym is specified.</p>
<p>It is possible to update content in GNUnet if that content was placed and obtained from a particular namespace. Updates are only possible for content in namespaces since this is the only way to assure that a malicious party can not supply counterfeited updates. Note that an update with GNUnet does not make the old content unavailable, GNUnet merely allows the publisher to point users to more recent versions. You can use the <code>-N</code> option to specify the future identifier of an update. When using this option, a GNUnet client that finds the current (<code>-t</code>) identifier will automatically begin a search for the update (<code>-N</code>) identifier. If you later publish an update under the (<code>-N</code>) identifier, both results will be given to the user.</p>
<p>You can use automatic meta-data extraction (based on libextractor) or the command-line option <code>-m</code> to specify meta-data. For the <code>-m</code> option you need to use the form keyword-type:value. For example, use &quot;-m os:Linux&quot; to specify that the operating system is Linux. Common meta-data types are &quot;author&quot;, &quot;title&quot;, &quot;mimetype&quot;, &quot;filename&quot;, &quot;language&quot;, &quot;subject&quot; and &quot;keywords&quot;. A full list can be obtained from the extract tool using the option <code>--list</code>. The meta-data is used to help users in searching for files on the network. The keywords are case-sensitive.</p>
<p>GNUnet supports two styles of publishing files on the network. Publishing a file means that a copy of the file is made in the local (!) database of the node. Indexing a file means that an index is added to the local (!) database with symbolic links to the file itself. The links will use the SHA-512 hash of the entire file as the filename. Indexing is generally significantly more efficient and the default choice. However, indexing only works if the indexed file can be read (using the same absolute path) by gnunet-service-fs. If this is not the case, indexing will fail (and gnunet-publish will automatically revert to publishing instead). Regardless of which method is used to publish the file, the file will be slowly (depending on how often it is requested and on how much bandwidth is available) dispersed into the network. If you publish or index a file and then leave the network, it will almost always NOT be available anymore.</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code> <var>LEVEL</var> | <code>--anonymity=</code><var>LEVEL</var></dt> 
<dd>This option can be used to specify additional anonymity constraints. The default is 1. If set to 0, GNUnet will publish the file non-anonymously and in fact sign the advertisement for the file using your peer's private key. This will allow other users to download the file as fast as possible, including using non-anonymous methods (discovery via DHT and CADET transfer). If you set it to 1 (default), you use the standard anonymous routing algorithm (which does not explicitly leak your identity). However, a powerful adversary may still be able to perform traffic analysis (statistics) to over time discovery your identity. You can gain better privacy by specifying a higher level of anonymity (using values above 1). This tells FS that it must hide your own requests in equivalent-looking cover traffic. This should confound an adversaries traffic analysis, increasing the time and effort it would take to discover your identity. However, it also can significantly reduce performance, as your requests will be delayed until sufficient cover traffic is available. The specific numeric value (for anonymity levels above 1) is simple: Given an anonymity level L (above 1), each request FS makes on your behalf must be hidden in L-1 equivalent requests of cover traffic (traffic your peer routes for others) in the same time-period. The time-period is twice the average delay by which GNUnet artificially delays traffic. Note that regardless of the anonymity level you choose, peers that cache content in the network always use anonymity level 1.</dd> 
<dt><code>-c</code> <var>FILENAME</var> | <code>--config=</code><var>FILENAME</var></dt> 
<dd>Use alternate config file FILENAME. If this option is not specified, the default is ~/.config/gnunet.conf.</dd> 
<dt><code>-D</code> | <code>--disable-extractor</code></dt> 
<dd>Disable use of GNU libextractor for finding additional keywords and metadata.</dd> 
<dt><code>-E</code> | <code>--enable-creation-time</code></dt> 
<dd>Enable use of creation time timestamp in metadata. Setting this information will leak information about the time at which a file was made available.</dd> 
<dt><code>-e</code> | <code>--extract</code></dt> 
<dd>Print the list of keywords that will be used for each file given the current options. Do not perform any indexing or publishing.</dd> 
<dt><code>-h</code> | <code>--help</code></dt> 
<dd>Print the help page.</dd> 
<dt><code>-k</code> <var>KEYWORD</var> | <code>--key=</code><var>KEYWORD</var></dt> 
<dd>Additional key to index the content with (to add multiple keys, specify multiple times). Each additional key is case-sensitive. Can be specified multiple times. The keyword is only applied to the top-level file or directory.</dd> 
<dt><code>-L</code> <var>LOGLEVEL</var> | <code>--loglevel=</code><var>LOGLEVEL</var></dt> 
<dd>Change the loglevel. Possible values for LOGLEVEL are ERROR, WARNING, INFO and DEBUG.</dd> 
<dt><code>-m</code> <var>TYPE:VALUE</var> | <code>--meta=</code><var>TYPE:VALUE</var></dt> 
<dd>For the main file (or directory), set the metadata of the given TYPE to the given VALUE. Note that this will not add the respective VALUE to the set of keywords under which the file can be found.</dd> 
<dt><code>-n</code> | <code>--noindex</code></dt> 
<dd>Executive summary: You probably don't need it. Do not index, full publishing. Note that directories, information for keyword search, namespace search and indexing data are always published (even without this option). With this option, every block of the actual files is stored in encrypted form in the block database of the local peer. While this adds security if the local node is compromised (the adversary snags your machine), it is significantly less efficient compared to on-demand encryption and is definitely not recommended for large files.</dd> 
<dt><code>-N</code> <var>ID</var> | <code>--next=</code><var>ID</var></dt> 
<dd>Specifies the next identifier of a future version of the file to be published under the same pseudonym. This option is only valid together with the <code>-P</code> option. This option can be used to specify what the identifier of an updated version will look like. Note that specifying <code>-i</code> and <code>-N</code> without <code>-t</code> is not allowed.</dd> 
<dt><code>-p</code> <var>PRIORITY</var> | <code>--prio=</code><var>PRIORITY</var></dt> 
<dd>Executive summary: You probably don't need it. Set the priority of the published content (default: 365). If the local database is full, GNUnet will discard the content with the lowest ranking. Note that ranks change over time depending on popularity. The default should be high enough to preserve the locally published content in favor of content that migrates from other peers.</dd> 
<dt><code>-P</code> <var>NAME</var> | <code>--pseudonym=</code><var>NAME</var></dt> 
<dd>For the top-level directory or file, places the file into the namespace identified by the pseudonym NAME. NAME must be a valid pseudonym managed by gnunet-identity(1).</dd> 
<dt><code>-r</code> <var>LEVEL</var> | <code>--replication=</code><var>LEVEL</var></dt> 
<dd>Set the desired replication level. If CONTENT_PUSHING is set to YES, GNUnet will push each block (for the file) LEVEL times to other peers before doing normal &quot;random&quot; replication of all content. This option can be used to push some content out into the network harder. Note that pushing content LEVEL times into the network does not guarantee that there will actually be LEVEL replicas.</dd> 
<dt><code>-s</code> | <code>--simulate-only</code></dt> 
<dd>When this option is used, gnunet-publish will not actually publish the file but just simulate what would be done. This can be used to compute the GNUnet URI for a file without actually sharing it.</dd> 
<dt><code>-t</code> <var>ID</var> | <code>--this=</code><var>ID</var></dt> 
<dd>Specifies the identifier under which the file is to be published under a pseudonym. This option is only valid together with the <code>-P</code> option.</dd> 
<dt><code>-u</code> <var>URI</var> | <code>--uri=</code><var>URI</var></dt> 
<dd>This option can be used to specify the URI of a file instead of a filename (this is the only case where the otherwise mandatory filename argument must be omitted). Instead of publishing a file or directory and using the corresponding URI, gnunet-publish will use this URI and perform the selected namespace or keyword operations. This can be used to add additional keywords to a file that has already been shared or to add files to a namespace for which the URI is known but the content is not locally available.</dd> 
<dt><code>-v</code> | <code>--version</code></dt> 
<dd>Print the version number.</dd> 
<dt><code>-V</code> | <code>--verbose</code></dt> 
<dd>Be verbose. Using this option causes gnunet-publish to print progress information and at the end the file identification that can be used to download the file from GNUnet.</dd>
</dl> <h2>EXAMPLES</h2> <h3>BASIC EXAMPLES</h3>
<p>Index a file COPYING:</p>

<p><code>gnunet-publish COPYING</code></p>
<p>Publish a file COPYING:</p>

<p><code>gnunet-publish -n COPYING</code></p>
<p>Index a file COPYING with the keywords <var>gpl</var> and <var>test</var>:</p>

<p><code>gnunet-publish -k gpl -k test COPYING</code></p>
<p>Index a file COPYING with description <var>GNU License</var>, mime-type <var>text/plain</var> and keywords <var>gpl</var> and <var>test:</var></p>

<p><code>gnunet-publish -m description:GNU License -k gpl -k test -m mimetype:text/plain COPYING</code></p> <h3>USING DIRECTORIES</h3>
<p>Index the files COPYING and AUTHORS with keyword <var>test</var> and build a directory containing the two files. Make the directory itself available under keyword <var>gnu</var> and disable keyword extraction using libextractor:</p>

<p><code>mkdir gnu; mv COPYING AUTHORS gnu/; gnunet-publish -k test -k gnu -D gnu/</code></p>
<p>Neatly publish an image gallery in kittendir/ and its subdirs with keyword <var>kittens</var> for the directory but no keywords for the individual files or subdirs (<code>-n</code>). Force description for all files.</p>

<p><code>gnunet-publish -n -m description:Kitten collection -k kittens kittendir/</code></p> <h3>SECURE PUBLISHING WITH NAMESPACES</h3>
<p>Publish file COPYING with pseudonym RIAA-2 (<code>-P</code>) and with identifier <b>gpl</b> (<code>-t</code>) and no updates.</p>

<p><code>gnunet-publish -P RIAA-2 -t gpl COPYING</code></p>
<p>Recursively index /home/ogg and build a matching directory structure. Publish the top-level directory into the namespace under the pseudonym <var>RIAA-2</var> (<code>-P</code>) under identifier <var>'MUSIC'</var> (<code>-t</code>) and promise to provide an update with identifier <var>'VIDEOS'</var> (<code>-N</code>):</p>

<p><code>gnunet-publish -P RIAA-2 -t MUSIC -N VIDEOS /home/ogg</code></p>
<p>Recursively publish (<code>-n</code>) /var/lib/mysql and build a matching directory structure, but disable the use of libextractor to extract keywords (<code>-n</code>). Print the file identifiers (<code>-V</code>) that can be used to retrieve the files. This will store a copy of the MySQL database in GNUnet but without adding any keywords to search for it. Thus only people that have been told the secret file identifiers printed with the <code>-V</code> option can retrieve the (secret?) files:</p>

<p><code>gnunet-publish -nV /var/lib/mysql</code></p>
<p>Create a namespace entry 'root' in namespace MPAA-1 and announce that the next update will be called 'next':</p>

<p><code>gnunet-publish -P MPAA-1 -t root -N next noise.mp3</code></p>
<p>Update the previous entry, do not allow any future updates:</p>

<p><code>gnunet-publish -P MPAA-1 -t next noise_updated.mp3</code></p> <h2>FILES</h2>
<p>~/.config/gnunet.conf GNUnet configuration file</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-extract/">extract</a>(1), gnunet-auto-share(1), gnunet-download(1), gnunet-fs-gtk(1), gnunet-identity(1), gnunet-search(1), gnunet.conf(5)</p>
<p>The full documentation for gnunet is maintained as a Texinfo manual. If the <a href="/docs/linux/man/1-info/">info</a>(1) and gnunet programs are properly installed at your site, the command</p>

<p><code>info gnunet</code></p>
<p>should give you access to the complete handbook,</p>

<p><code>info gnunet-c-tutorial</code></p>
<p>will give you access to a tutorial for developers.</p>
<p>Depending on your installation, this information is also available in gnunet(7) and gnunet-c-tutorial(7).</p> <h2>BUGS</h2>
<p>Report bugs by using <a href="https://bugs.gnunet.org">https://bugs.gnunet.org</a> or by sending electronic mail to &lt;<a href="mailto:gnunet-developers@gnu.org">gnunet-developers@gnu.org</a>&gt;.</p>
