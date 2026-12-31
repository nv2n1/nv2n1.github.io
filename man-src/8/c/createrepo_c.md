---
title: "createrepo_c(8)"
name: "createrepo_c"
section: "8"
letter: "c"
url: "/docs/linux/man/8-createrepo_c/"
description: "createrepo_c – Create rpm-md format (xml-rpm-metadata) repository"
---

<p>createrepo_c – Create rpm-md format (xml-rpm-metadata) repository</p> <h2>SYNOPSIS</h2>
<pre><code>createrepo_c [options] &lt;directory&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Uses rpm packages from &lt;directory&gt; to create repodata.</p>
<p>If compiled with libmodulemd support modular metadata inside &lt;directory&gt; identified by the patterns below and all their compressed variants are automatically collected, merged and added to the repodata.</p>
<p>The patterns are:</p> <ul> <li>*.modulemd.yaml (recommended file name: N:S:V:C:A.modulemd.yaml)</li> <li>*.modulemd-defaults.yaml (recommended file name: N.modulemd-defaults.yaml)</li> <li>modules.yaml (recommended way of importing multiple documents at once)</li>
</ul>
<h2>OPTIONS</h2> <h3>-V --version</h3>
<p>Show program's version number and exit.</p> <h3>-q --quiet</h3>
<p>Run quietly.</p> <h3>-v --verbose</h3>
<p>Run verbosely.</p> <h3>-x --excludes PACKAGE_NAME_GLOB</h3>
<p>Path patterns to exclude, can be specified multiple times. The patterns are matched against relative paths to RPMs. Note that the feature uses <b>g_pattern_match()</b> function, not <b>glob()</b>, for semantic differences see https://developer.gnome.org/glib/stable/glib-Glob-style-pattern-matching.html</p> <h3>--basedir BASEDIR</h3>
<p>Basedir for path to directories.</p> <h3>-u --baseurl URL</h3>
<p>Optional base URL location for all files.</p> <h3>-g --groupfile GROUPFILE</h3>
<p>Path to groupfile to include in metadata.</p> <h3>-s --checksum CHECKSUM_TYPE</h3>
<p>Choose the checksum type used in repomd.xml and for packages in the metadata. The default is now sha256.</p> <h3>-p --pretty</h3>
<p>Make sure all xml generated is formatted (default)</p> <h3>-p --no-pretty</h3>
<p>Minify the generated xml content. On average this reduces compressed size by 2%.</p> <h3>-d --database</h3>
<p>DEPRECATED: Generate sqlite databases for use with yum.</p> <h3>--no-database</h3>
<p>Do not generate sqlite databases in the repository.</p> <h3>--update</h3>
<p>If metadata already exists in the outputdir and an rpm is unchanged (based on file size and mtime) since the metadata was generated, reuse the existing metadata rather than recalculating it. In the case of a large repository with only a few new or modified rpms this can significantly reduce I/O and processing time.</p> <h3>--update-md-path</h3>
<p>Existing metadata from this path are loaded and reused in addition to those present in the outputdir (works only with --update). Can be specified multiple times.</p> <h3>--skip-stat</h3>
<p>Skip the stat() call on a --update, assumes if the filename is the same then the file is still the same (only use this if you're fairly trusting or gullible).</p> <h3>--split</h3>
<p>Run in split media mode. Rather than pass a single directory, take a set of directories corresponding to different volumes in a media set. Meta data is created in the first given directory</p> <h3>-i --pkglist FILENAME</h3>
<p>Specify a text file which contains the complete list of files to include in the repository from the set found in the directory. File format is one package per line, no wildcards or globs.</p> <h3>-n --includepkg PACKAGE</h3>
<p>Specify pkgs to include on the command line. Takes urls as well as local paths.</p> <h3>--recycle-pkglist</h3>
<p>Useful only with <b>--update</b>. Read the list of packages from old metadata, and reuse it instead of (perhaps expensive) directory traversal. This doesn't collide with explicitly selected packages by <b>--pkglist</b> or <b>--includepkg</b>, such packages are appended to the recycled list. This option is useful for I/O optimal repo modifications (package removal by <b>--exclude</b>, and additions with <b>--pkglist</b>).</p> <h3>-o --outputdir URL</h3>
<p>Optional output directory.</p> <h3>-S --skip-symlinks</h3>
<p>Ignore symlinks of packages.</p> <h3>--changelog-limit NUM</h3>
<p>Only import the last N changelog entries, from each rpm, into the metadata.</p> <h3>--unique-md-filenames</h3>
<p>Include the file's checksum in the metadata filename, helps HTTP caching (default).</p> <h3>--simple-md-filenames</h3>
<p>Do not include the file's checksum in the metadata filename.</p> <h3>--retain-old-md NUM</h3>
<p>Specify NUM to 0 to remove all repodata present in old repomd.xml or any other positive number to keep all old repodata. Use --compatibility flag to get the behavior of original createrepo: Keep around the latest (by timestamp) NUM copies of the old repodata (works only for primary, filelists, other and their DB variants).</p> <h3>--distro DISTRO</h3>
<p>Distro tag and optional cpeid: --distro'cpeid,textname'.</p> <h3>--content CONTENT_TAGS</h3>
<p>Tags for the content in the repository.</p> <h3>--repo REPO_TAGS</h3>
<p>Tags to describe the repository itself.</p> <h3>--revision REVISION</h3>
<p>User-specified revision for this repository.</p> <h3>--set-timestamp-to-revision</h3>
<p>Set timestamp fields in repomd.xml and last modification times of created repodata to a value given with --revision. This requires --revision to be a timestamp formatted in 'date +%s' format.</p> <h3>--read-pkgs-list READ_PKGS_LIST</h3>
<p>Output the paths to the pkgs actually read useful with --update.</p> <h3>--workers</h3>
<p>Number of workers to spawn to read rpms.</p> <h3>--xz</h3>
<p>Use xz for repodata compression.</p> <h3>--compress-type COMPRESSION_TYPE</h3>
<p>Which compression type to use. Supported compressions are: bz2, gz, zck, zstd, xz.</p> <h3>--general-compress-type COMPRESSION_TYPE</h3>
<p>Which compression type to use (even for primary, filelists and other xml).</p> <h3>--zck</h3>
<p>Generate zchunk files as well as the standard repodata.</p> <h3>--zck-dict-dir ZCK_DICT_DIR</h3>
<p>Directory containing compression dictionaries for use by zchunk</p> <h3>--keep-all-metadata</h3>
<p>Keep all additional metadata (not primary, filelists and other xml or sqlite files, nor their compressed variants) from source repository during update (default).</p> <h3>--discard-additional-metadata</h3>
<p>Discard all additional metadata (not primary, filelists and other xml or sqlite files, nor their compressed variants) from source repository during update.</p> <h3>--compatibility</h3>
<p>Enforce maximal compatibility with classical createrepo (Changes --retain-old-md behavior, defaults to Gzip for compression).</p> <h3>--retain-old-md-by-age AGE</h3>
<p>During --update, remove all files in repodata/ which are older then the specified period of time. (e.g. '2h', '30d', ...). Available units (m - minutes, h - hours, d - days)</p> <h3>-c --cachedir CACHEDIR.</h3>
<p>Set path to cache dir</p> <h3>--deltas</h3>
<p>Tells createrepo to generate deltarpms and the delta metadata.</p> <h3>--oldpackagedirs PATH</h3>
<p>Paths to look for older pkgs to delta against. Can be specified multiple times.</p> <h3>--num-deltas INT</h3>
<p>The number of older versions to make deltas against. Defaults to 1.</p> <h3>--max-delta-rpm-size MAX_DELTA_RPM_SIZE</h3>
<p>Max size of an rpm that to run deltarpm against (in bytes).</p> <h3>--local-sqlite</h3>
<p>Gen sqlite DBs locally (into a directory for temporary files). Sometimes, sqlite has a trouble to gen DBs on a NFS mount, use this option in such cases. This option could lead to a higher memory consumption if TMPDIR is set to /tmp or not set at all, because then the /tmp is used and /tmp dir is often a ramdisk.</p> <h3>--cut-dirs NUM</h3>
<p>Ignore NUM of directory components in location_href during repodata generation</p> <h3>--location-prefix PREFIX</h3>
<p>Append this prefix before location_href in output repodata</p> <h3>--repomd-checksum CHECKSUM_TYPE</h3>
<p>Checksum type to be used in repomd.xml</p> <h3>--error-exit-val</h3>
<p>Exit with retval 2 if there were any errors during processing (option deprecated, on by default)</p> <h3>--ignore-lock</h3>
<p>Expert (risky) option: Ignore an existing .repodata/. (Remove the existing .repodata/ and create an empty new one to serve as a lock for other createrepo instances. For the repodata generation, a different temporary dir with the name in format .repodata.time.microseconds.pid/ will be used). NOTE: Use this option on your own risk! If two createrepos run simultaneously, then the state of the generated metadata is not guaranteed - it can be inconsistent and wrong.</p>
