---
title: "ppa-create(1)"
name: "ppa-create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-ppa-create/"
description: "ppa create – registers a new PPA in Launchpad"
---

<p>ppa create – registers a new PPA in Launchpad</p> <h2>SYNOPSIS</h2>
<pre><code>ppa create [-h | --help] [--owner-name | --team-name &lt;name&gt;] [-a | --architectures] [--all-arches | --all-architectures] [--default-architectures] [--displayname] [--ppa-dependencies] [--pocket] [-P | --private] [--public] [--publish] [--no-publish] &lt;ppa-name&gt;</code></pre><h2>DESCRIPTION</h2>
<p>The <b>ppa create</b> command adds a new Personal Package Archive (PPA) to the <i>Launchpad</i> project management web application.</p>
<p>Most of the settings that are configurable from the Launchpad website can be specified as arguments to this command, with the intent to make it straightforward to create and customize PPAs with a single command line. These configured parameters can later be changed via the website or the <b>ppa set</b>(1) command as desired.</p>
<p>The command will then display some information on using the PPA. This information display can be suppressed via the global <b>--quiet</b> argument.</p> <h2>OPTIONS</h2>
<p>The following options are used by the <b>ppa create</b> command.</p>
<p>--owner-name | --team-name &lt;name&gt;</p>
<p>Instead of the currently logged in Launchpad user, create the new PPA under the given owner or team name. The current user must be a member or otherwise authorized to create PPAs within that namespace.</p>
<p>-a | --architectures</p>
<p>A comma-separated list of hardware architectures to use. This can be used to reduce the number of architectures in order to minimize build and/or test time (by excluding slower architectures), or to opt-in to special alternative architectures (which may require special authorization by Launchpad's administrators).</p><p>Note that this setting can be useful to place in the global config file (see the <b>ppa-dev-tools</b>(1) man page for details) with the desired set of architectures to always run against by default.</p> <p>--all-arches | --all-architectures</p>
<p>Enable all architectures generally available to Launchpad PPAs. The <b>ppa create</b> command already enables all architectures if no other architectural parameters are specified, so this option is not generally needed. However, if the <i>architectures</i> setting is set in the global config file to a subset of architectures, this option can be used to override it.</p>
<p>--default-architectures</p>
<p>Enable only the standard architectures that the Launchpad website sets by default for new PPAs. Generally this corresponds to a minimal set of the most common architecture(s).</p>
<p>--displayname</p>
<p>A short title for the PPA's web page on Launchpad.</p>
<p>--ppa-dependencies &lt;ppa-1[,ppa-2[,...]]&gt;</p>
<p>The set of other PPAs this PPA should use for satisfying build dependencies. The ppa names should be listed without the 'ppa:' prefix. For instance:</p><p>$ ppa create --ppa-dependencies ateam/ppa-1,ateam/ppa-2 ppa:me/myppa</p> <p>--pocket</p>
<p>Controls how the Launchpad builders satisfy dependencies from the Ubuntu primary archive when building packages uploaded to the PPA. These packages are placed into groupings called 'pockets'. Pockets allow users to balance their risk exposure to software defects against the extent of updates they gain when updating their system, by individually selecting which pockets to allow.</p><p>For PPAs, this works a bit differently: rather than picking individual pockets, Launchpad allows PPAs to select between five different configuration levels, each defining a specific sets of pockets. The <b>--pocket</b> option allows specifying which level to use:</p>
<p><i>release</i></p>
<p>This allows taking build dependencies ONLY from the versions of packages in the given Ubuntu series release (up to its most recent point release). Corresponds to &quot;Basic (only released packages)&quot; in the Launchpad +edit-dependencies web page.</p>
<p><i>security</i></p>
<p>Package updates from both <i>release</i> and also the incremental critical fixes for security issues are used for build dependencies. Corresponds to &quot;Security (basic dependencies and important security updates)&quot; in the Launchpad +edit-dependencies web page.</p>
<p><i>updates</i></p>
<p>In addition to the <i>security</i> updates on top of the basic <i>release</i> packages, this also includes all the usual stability updates, including general bug fixes as well as selected backports of upstream microreleases where deemed adequately safe. This is the default update configuration for a standard Ubuntu installation, and thus is also the standard default configuration of PPAs. Corresponds to &quot;Default (security dependencies and recommended updates)&quot; in the Launchpad +edit-dependencies web page.</p>
<p><i>proposed</i></p>
<p>The -proposed pocket carries newly introduced fixes and improvements on top of the <i>release</i> + <i>security</i> + <i>updates</i> configuration. The package updates in this pocket are generally intended to move to the -updates pocket once they've been adequately reviewed and tested. Corresponds to &quot;Proposed (default dependencies and proposed updates)&quot; in the Launchpad +edit-dependencies web page.</p><p>Enabling this is strongly recommended for PPAs containing packages intended for being uploaded to the Ubuntu development series.</p> <p><i>backports</i></p>
<p>This enables the -backports pocket, which contains new major releases of software and the new features (and bugs!) that come with them, on top of the <i>release</i> + <i>security</i> + <i>updates</i> configuration. Notably, this does <i>not</i> include the -proposed. Corresponds to &quot;Backports (default dependencies and unsupported updates)&quot; in the Launchpad +edit-dependencies web page.</p><p>This is not recommended to be enabled for primary archive distro packaging work, except for updates intended for inclusion in the -backports pocket.</p> <p>-P | --private</p>
<p>Restrict access to the PPA to its owner and subscribers. This can only be changed if the archive has never had any sources published and the owner/group has permission to do so.</p><p>Note that Autopkgtest cannot run against private PPAs, so the <b>ppa</b> <b>tests</b> command cannot be used with them.</p> <p>--public</p>
<p>Allow access to the PPA to anyone, thereby reversing the <b>--private</b> setting where Launchpad permits. This is the default for new PPAs.</p>
<p>--publish</p>
<p>Allow built packages in the PPA to be made available for download. This is the default for new PPAs, and reverses the <b>--no-publish</b> setting.</p>
<p>--no-publish</p>
<p>Do not make packages in the PPA available for public download. They will still be built, however, but Autopkgtests will not be runnable against them.</p>
 <h2>REPORTING BUGS</h2>
<p>Report bugs at <a href="https://bugs.launchpad.net/ppa-dev-tools">https://bugs.launchpad.net/ppa-dev-tools</a> .</p> <h2>SEE ALSO</h2>
<p><b>ppa-dev-tools</b>(1), <b>ppa-set</b>(1), <b>ppa-destroy</b>(1).</p> <h2>PPA</h2>
<p>Part of the <b>ppa-dev-tools</b>(1) suite.</p>
