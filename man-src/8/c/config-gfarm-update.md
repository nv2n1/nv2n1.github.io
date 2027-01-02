---
title: "config-gfarm-update(8)"
name: "config-gfarm-update"
section: "8"
letter: "c"
url: "/docs/linux/man/8-config-gfarm-update/"
description: "config-gfarm-update – upgrades/updates metadata server of Gfarm"
---

<p>config-gfarm-update – upgrades/updates metadata server of Gfarm</p> <h2>SYNOPSIS</h2>
<p>config-gfarm-update [options]</p><p>config-gfarm-update --update [options]</p><h2>DESCRIPTION</h2>
<p><b>config-gfarm-update</b> upgrades/updates the backend database of a metadata server. Unless the metadata server is configured as the private mode, the root privilege is required to run this command. It reads the configuration file for <b>gfmd</b> (gfmd.conf), in order to get information for accessing the backend database.</p>
<p><b>config-gfarm-update</b> can enable the following features of the backend database:</p>

<p>•XML Path Language (XPath) support [-X]</p>

<p>•Metadata replication among metadata servers [-r]</p>

<p>•Checksum calculation [-d]</p>
<p>Whether the backend database supports those features or not is initially configured by <b>config-gfarm</b>. If you would like to enable a feature after the configuration, run <b>config-gfarm-update --update</b> with an option surrounded by [ ] in the list above.</p>
<p><b>config-gfarm-update</b> is also used for upgrading the backend database. Sometimes Gfarm contains incompatible changes against older releases. With <b>--update</b> option, <b>config-gfarm-update</b> edits table schema and/or data in the database for upgrading, if needed.</p>
<p>When you update/upgrade the metadata server, you must stop <b>gfmd</b> beforehand. If there are some metadata servers in a file system, run <b>config-gfarm-update</b> on every metadata servers. After the update/upgrade, it starts a metadata server on the host.</p>
<p>Like <b>config-gfarm</b>, also <b>config-gfarm-update</b> has <b>-t</b> option which shows values of all configurable parameters, like this:</p>
 <pre>$ config-gfarm-update -t
prefix [--prefix]:
metadata backend    [-b]: postgresql
metadata directory  [-l]: /var/gfarm-pgsql
postgresql admin user        [-U]: postgres
postgresql admin password    [-W]: (auto generated)
postgresql user              [-u]: gfarm
postgresql password          [-w]: (auto generated)
postgresql prefix            [-P]: /usr
postgresql version           [-V]: 8.4
postgresql XML supported     [-X]: no
postgresql data checksum support
                             [-E]: no
portmaster port              [-p]: 10602
metadata replication         [-r]: yes
metadata journal directory   [-j]: /var/gfarm-metadata/journal
digest type                  [-d]: md5</pre> <p>It is recommended to execute <b>config-gfarm-update -t</b> before update/upgrade.</p>
<p>In case that the backend database is PostgreSQL and <b>config-gfarm-update</b> is executed without <b>--update</b> option, <b>psql</b> command is invoked. <b>psql</b> is a front-end terminal to the backend database. It enables you to type in queries interactively. This is useful since a connection from <b>psql</b> to the PostgreSQL server is established automatically.</p> <h2>OPTIONS</h2>
<p><b>--prefix</b> <i>path</i></p>
<p>If this option is given, <b>config-gfarm-update</b> reads PREFIX/etc/gfmd.conf as the configuration file of <b>gfmd</b>. By default, it reads %%SYSCONFDIR%%/etc/gfmd.conf.</p>
<p><b>-P</b> <i>prefix</i></p>
<p>Specify an installation prefix of the backend database (e.g. /usr/local). When <b>config-gfarm-update</b> executes a PostgreSQL command such as <b>psql</b>, it assumes the command is installed under the given prefix. If this option is omitted, <b>config-gfarm-update</b> searches directories listed in the environment variable <b>PATH</b> for the commands.</p>
<p><b>-l</b> <i>path</i></p>
<p>Specify a path to the directory where the backend database puts files to store metadata of Gfarm.</p><p>If the backend database is PostgreSQL, the directory is commonly called PGDATA directory. The default is PREFIX/var/gfarm-pgsql where PREFIX is a prefix given by <b>--prefix</b> option.</p> <p><b>-f</b> <i>file</i></p>
<p>When <b>config-gfarm-update</b> invokes <b>psql</b> as a front-end terminal to PostgreSQL, <b>config-gfarm-update</b> passes <b>-f</b> option and the given <i>file</i> argument to <b>psql</b>. <b>psql</b> interprets commands written in the file, instead of reading commands interactively. This option is ignored when also <b>--update</b> option is specified.</p>
<p><b>-o</b> <i>option</i></p>
<p>When <b>config-gfarm-update</b> invokes <b>psql</b> as a front-end terminal to PostgreSQL, <b>config-gfarm-update</b> also passes the given option to <b>psql</b>. This option is ignored when also <b>--update</b> option is specified.</p>
<p><b>-j</b> <i>file</i></p>
<p>Specify a path to the directory where <b>gfmd</b> puts journal files. The default value is PREFIX/var/gfarm-metadata/journal where PREFIX is a prefix given by <b>--prefix</b> option.</p>
<p><b>--help</b></p>
<p>Show usage, then exit.</p>
<p><b>-t</b></p>
<p>Show values of configurable parameters in human readable format, then exit immediately.</p>
<p><b>-N</b></p>
<p>Do not start <b>gfmd</b> after update/upgrade. This option takes effect only when also <b>--update</b> option is specified.</p>
<p><b>-r</b></p>
<p>Enable metadata replication among metadata servers. This option takes effect only when also <b>--update</b> option is specified.</p>
<p><b>-d</b></p>
<p>Enable checksum calculation and specify the digest type of the checksum. The <i>digest_type</i> argument is a lower-case name which is supported by the OpenSSL library on the host, such as &quot;md5&quot;.</p>
<p><b>-X</b></p>
<p>Enable XML Path Language (XPath) support for querying XML extended attributes. This option takes effect only when also <b>--update</b> option is specified.</p> <h2>FILES</h2>
<p>%%SYSCONFDIR%%/gfmd.conf</p>
<p>configuration file for <b>gfmd</b></p> <h2>SEE ALSO</h2>
<p><b>config-gfarm</b>(8), <b>gfmd</b>(8), <b><a href="/docs/linux/man/1-psql/">psql</a></b>(1)</p>
