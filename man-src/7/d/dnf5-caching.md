---
title: "dnf5-caching(7)"
name: "dnf5-caching"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-caching/"
description: "dnf5-caching – Caching"
---

<p>dnf5-caching – Caching</p> <h2>DESCRIPTION</h2>
<p>This page aims to provide an overview of the various instruments, such as configuration options, command-line parameters, and commands, available in DNF5 for manipulating cached data and their associated scenarios.</p> <h2>CACHED DATA LOCATION</h2>
<p>Following directory structure illustrates a typical DNF5 cache directory:</p> 
<pre>/var/cache/libdnf5/
├── fedora-*
│   ├── metalink.xml
│   ├── repodata
│   │   ├── *-comps-Everything.x86_64.xml
│   │   ├── *-primary.xml.zck
│   │   └── repomd.xml
│   └── solv
│       ├── fedora-group.solvx
│       └── fedora.solv
├── temporary_files.toml
└── updates-*
    ├── metalink.xml
    ├── packages
    │   └── bash-5.2.21-1.fc38.x86_64.rpm
    ├── repodata
    │   ├── *-primary.xml.zck
    │   ├── *-updateinfo.xml.zck
    │   ├── *-comps-Everything.x86_64.xml.gz
    │   └── repomd.xml
    └── solv
        ├── updates-group.solvx
        ├── updates-updateinfo.solvx
        └── updates.solv
</pre>
<p>The default root cache directory is <b>/var/cache/libdnf5</b>, but when DNF5 runs as another user, it uses the cache from <b>~/.cache/libdnf5</b> with the same structure. The root cache directory can be redefined using the <b>system_cachedir</b> configuration option, and the user cachedir with the <b>cachedir</b> option.</p>
<p>Within the cache directory, there are subdirectories corresponding to each configured repository, such as <b>fedora-*</b> and <b>updates-*</b>. These contain metadata files in the <b>repodata</b> directory and solver-generated cached files in the <b>solv</b> directory. The solver files, used to enhance performance in resolving package dependencies or running queries, can be enabled or disabled on a repository level through the <b>build_cache</b> configuration option. The <b>packages</b> directory may store downloaded packages from a repository, and a <b>metalink</b> or <b>mirrorlist</b> file provides information on the remote locations of the repository data.</p>
<p>Additionally, the root cache directory contains a <b>temporary_files.toml</b> file related to temporarily stored packages in the system.</p> <h2>METADATA TYPES</h2>
<p>There are several types of metadata downloaded from remote locations and processed in DNF5.</p>
<p>Some metadata is mandatory and always considered. The main repository metadata file, <b>repomd.xml</b>, contains information about specific metadata type files related to a repository, such as checksums, file sizes, and their locations in the metadata hierarchy. Another mandatory file is the <b>primary</b> metadata file, providing detailed information about available packages, including package names, versions, dependencies, etc. <b>modules</b> metadata is also downloaded and processed.</p>
<p>Other metadata types are optional and can be loaded into DNF5 in the following ways:</p> <ul> <li>Explicit user request by adding the requested type to the <b>optional_metadata_types</b> configuration option</li> <li>Automatically during runtime, depending on the CLI command used</li> <li>For <b>filelists</b> metadata, when the user passes any filepath argument</li>
</ul><p>Here is the list of supported optional metadata types:</p> <ul> <li><b>comps</b>: Metadata containing package groups and environment descriptions</li> <li><b>filelists</b>: Information about all files provided by packages</li> <li><b>updateinfo</b>: Security-related updates and advisories information</li> <li><b>presto</b>: Information related to delta RPMs</li> <li><b>other</b>: Additional metadata, such as changelogs</li>
</ul><p>If the required metadata is not present in the system, it can result in different scenarios, such as returning an empty query, error output for no match for an argument, or an error when resolving a transaction.</p> <h2>CACHING PACKAGES</h2>
<p>By default, DNF5 does not cache downloaded package data, as the <b>keepcache</b> option is configured to <b>False</b>. With this setting, every time DNF5 downloads a package from the remote location, it tracks it within the <b>temporary_files.toml</b> in the repository cache directory. After the next successful transaction run, all the files are removed based on this list. This process occurs only when the transaction contains any inbound action; otherwise, packages are retained, considering potential use cases.</p>
<p>When the keepcache option is set to <b>True</b>, downloaded files are not tracked, and they could be removed later, either manually or by executing the <b>clean</b> command, for example, <b>dnf5 clean packages</b>.</p>
<p>Packages are always retained when downloaded using the <b>download</b> command.</p> <h2>SHARING ROOT CACHE AMONG USERS</h2>
<p>Typically, DNF5 is run with superuser privileges to make system changes. However, there are scenarios where executing queries without elevated privileges is sufficient. In such cases, we may need to download the entire repository metadata for the user account from the remote, even if there is existing data in the root's cache.</p>
<p>In DNF5, when checking for empty, expired, or invalid repository metadata while running under a non-root account, we first examine the root's location. If metadata is present there, it is copied to the user cache location. Note that this cloning of metadata is optimized when copy-on-write functionality is present on the filesystem, such as with btrfs.</p> <h2>CACHEONLY OPTION VS PARAMETER</h2>
<p>To instruct DNF5 to operate exclusively with cached data, avoiding downloads from remote locations, two instruments are available. First, using the <b>cacheonly</b> configuration option, we can specify either <b>metadata</b> to utilize only repository metadata from the cache or <b>all</b> to include the entire cache, disallowing any package downloads. Alternatively, when the <b>--cacheonly</b> parameter is employed, it automatically sets the configuration option to <b>all</b>, resulting in a fully cache-driven operation.</p>
<p>Using the <b>metadata</b> value for the <b>cacheonly</b> configuration can be advantageous when optional repositories are temporarily unavailable or when we know they are unnecessary for our current use case. It is also useful when cached metadata is not the latest or has expired but is still functional.</p> <h2>DELETE, CREATE, UPDATE</h2>
<p>The following commands are used for manual cache deletion and creation:</p> <pre><b>dnf5-clean(8)</b>, Clean command
<b>dnf5-makecache(8)</b>, Makecache command</pre>

<p>To force metadata update before executing a command, use the <b>--refresh</b> parameter.</p> <h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
