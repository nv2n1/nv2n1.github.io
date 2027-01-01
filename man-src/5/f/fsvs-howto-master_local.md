---
title: "fsvs-howto-master_local(5)"
name: "fsvs-howto-master_local"
section: "5"
letter: "f"
url: "/docs/linux/man/5-fsvs-howto-master_local/"
description: "HOWTO: Master/Local repositories –"
---

<p>HOWTO: Master/Local repositories –</p>
<p>This HOWTO describes how to use a single working copy with multiple repositories. This HOWTO describes how to use a single working copy with multiple repositories.</p>
<p>Please read the <b>HOWTO: Backup</b> first, to know about basic steps using FSVS.</p> <h2>Rationale</h2>
<p>If you manage a lot of machines with similar or identical software, you might notice that it's a bit of work keeping them all up-to-date. Sure, automating distribution via rsync or similar is easy; but then you get identical machines, or you have to play with lots of exclude patterns to keep the needed differences.</p>
<p>Here another way is presented; and even if you don't want to use FSVS for distributing your files, the ideas presented here might help you keep your machines under control.</p> <h2>Preparation, repository layout</h2>
<p>In this document the basic assumption is that there is a group of (more or less identical) machines, that share most of their filesystems.</p>
<p>Some planning should be done beforehand; while the ideas presented here might suffice for simple versioning, your setup can require a bit of thinking ahead.</p>
<p>This example uses some distinct repositories, to achieve a bit more clarity; of course these can simply be different paths in a single repository (see <b>Using a single repository</b> for an example configuration).</p>
<p>Repository in URL base:<b></b></p>

<pre>  trunk/
    bin/
      ls
      true
    lib/
      libc6.so
      modules/
    sbin/
      mkfs
    usr/
      local/
      bin/
      sbin/
  tags/
  branches/
</pre>
<p>Repository in URL machine1<b> (similar for machine2):</b></p>

<pre>  trunk/
    etc/
      HOSTNAME
      adjtime
      network/
        interfaces
      passwd
      resolv.conf
      shadow
    var/
      log/
        auth.log
        messages
  tags/
  branches/
</pre> <h3>User data versioning</h3>
<p>If you want to keep the user data versioned, too, a idea might be to start a new working copy in <b>every</b> home directory; this way</p>
<ul> <li>the system- and (several) user-commits can be run in parallel,</li> <li>the intermediate home<b> directory in the repository is not needed, and</b></li> <li>you get a bit more isolation (against FSVS failures, out-of-space errors and similar).</li> <li>Furthermore FSVS can work with smaller file sets, which helps performance a bit (less dentries to cache at once, less memory used, etc.).</li>
</ul>

<pre>  A/
      Andrew/
            .bashrc
            .ssh/
            .kde/
    Alexander/
            .bashrc
            .ssh/
            .kde/
  B/
      Bertram/</pre>
<p>A cronjob could simply loop over the directories in /home<b>, and call fsvs for each one; giving a target URL name is not necessary if every home-directory is its own working copy.</b></p>
<p><b>Note:</b></p>
<p>URL names can include a forward slash /<b> in their name, so you might give the URLs names like home/Andrew</b> - although that should not be needed, if every home directory is a distinct working copy.</p> <h2>Using master/local repositories</h2>
<p>Imagine having 10 similar machines with the same base-installation.</p>
<p>Then you install one machine, commit that into the repository as base/trunk<b>, and make a copy as base/released</b>.</p>
<p>The other machines get base/released<b> as checkout source, and another (overlaid) from eg. machine1/trunk</b>. <br/> Per-machine changes are always committed into the machineX/trunk<b> of the per-machine repository; this would be the host name, IP address, and similar things.</b></p>
<p>On the development machine all changes are stored into base/trunk<b>; if you're satisfied with your changes, you merge them (see </b><b>Branching, tagging, merging</b><b>) into base/released</b><b>, whereupon all other machines can update to this latest version.</b></p>
<p>So by looking at machine1/trunk<b> you can see the history of the machine-specific changes; and in base/released</b> you can check out every old version to verify problems and bugs.</p>
<p><b>Note:</b></p>
<p>You can take this system a bit further: optional software packages could be stored in other subtrees. They should be of lower priority than the base tree, so that in case of conflicts the base should always be preferred (but see <b>1</b>).</p>
<p>Here is a small example; machine1<b> is the development machine, machine2</b> is a <i>client</i>.</p>

<pre>  machine1$ fsvs urls name:local,P:200,svn+ssh://lserver/per-machine/machine1/trunk
  machine1$ fsvs urls name:base,P:100,http://bserver/base-install1/trunk
    # Determine differences, and commit them
  machine1$ fsvs ci -o commit_to=local /etc/HOSTNAME /etc/network/interfaces /var/log
  machine1$ fsvs ci -o commit_to=base /
</pre>
<p>Now you've got a base-install in your repository, and can use that on the other machine:</p>

<pre>  machine2$ fsvs urls name:local,P:200,svn+ssh://lserver/per-machine/machine2/trunk
  machine2$ fsvs urls name:base,P:100,http://bserver/base-install1/trunk
  machine2$ fsvs sync-repos
    # Now you see differences of this machines' installation against the other:
  machine2$ fsvs st
    # You can see what is different: 
  machine2$ fsvs diff /etc/X11/xorg.conf
    # You can take the base installations files:
  machine2$ fsvs revert /bin/ls
    # And put the files specific to this machine into its repository:
  machine2$ fsvs ci -o commit_to=local /etc/HOSTNAME /etc/network/interfaces /var/log
</pre>
<p>Now, if this machine has a harddisk failure or needs setup for any other reason, you boot it (eg. via PXE, Knoppix or whatever), and do (<b>3</b>)</p>

<pre>  # Re-partition and create filesystems (if necessary) 
  machine2-knoppix$ fdisk ...
  machine2-knoppix$ mkfs ...
    # Mount everything below /mnt
  machine2-knoppix$ mount &lt;partition[s]&gt; /mnt/[...]
  machine2-knoppix$ cd /mnt
    # Do a checkout below /mnt
  machine2-knoppix$ fsvs co -o softroot=/mnt &lt;urls&gt;
</pre> <h2>Branching, tagging, merging</h2>
<p>Other names for your branches (instead of trunk<b>, tags</b> and branches<b>) could be unstable</b>, testing<b>, and stable</b>; your production machines would use stable<b>, your testing environment testing</b>, and in unstable<b> you'd commit all your daily changes.</b></p>
<p><b>Note:</b></p>
<p>Please note that there's no merging mechanism in FSVS; and as far as I'm concerned, there won't be. Subversion just gets automated merging mechanisms, and these should be fine for this usage too. (<b>4</b>)</p> <h3>Thoughts about tagging</h3>
<p>Tagging works just like normally; although you need to remember to tag more than a single branch. Maybe FSVS should get some knowledge about the subversion repository layout, so a fsvs tag<b> would tag all repositories at once? It would have to check for duplicate tag-names (eg. on the base</b> -branch), and just keep it if it had the same copyfrom-source.</p>
<p>But how would tags be used? Define them as source URL, and checkout? Would be a possible case.</p>
<p>Or should fsvs tag<b> do a </b><i>merge</i><b> into the repository, so that a single URL contains all files currently checked out, with copyfrom-pointers to the original locations? Would require using a single repository, as such pointers cannot be across different repositories. If the committed data includes the $FSVS_CONF/</b><i>.../Urls file, the original layout would be known, too - although to use it a </i><b>sync-repos</b><i> would be necessary.</i></p> <h2>Using a single repository</h2>
<p>A single repository would have to be partitioned in the various branches that are needed for bookkeeping; see these examples.</p>
<p>Depending on the number of machines it might make sense to put them in a 1- or 2 level deep hierarchy; named by the first character, like</p>

<pre>  machines/
    A/
      Axel/
      Andreas/
    B/
      Berta/
    G/
      Gandalf/</pre> <h3>Simple layout</h3>
<p>Here only the base system gets branched and tagged; the machines simply backup their specific/localized data into the repository.</p>

<pre># For the base-system:
  trunk/
    bin/
    usr/
    sbin/
  tags/
    tag-1/
  branches/
    branch-1/
# For the machines:
  machines/
    machine1/
      etc/
        passwd
        HOSTNAME
    machine2/
      etc/
        passwd
        HOSTNAME</pre> <h3>Per-area</h3>
<p>Here every part gets its trunk<i>, branches</i> and tags:<i></i></p>

<pre>  base/
    trunk/
      bin/
      sbin/
      usr/
    tags/
      tag-1/
    branches/
      branch-1/
  machine1/
    trunk/
      etc/
       passwd
       HOSTNAME
    tags/
      tag-1/
    branches/
  machine2/
    trunk/
      etc/
       passwd
       HOSTNAME
    tags/
    branches/</pre> <h3>Common trunk, tags, and branches</h3>
<p>Here the base-paths trunk<i>, tags</i> and branches<i> are shared:</i></p>

<pre>  trunk/
    base/
      bin/
      sbin/
      usr/
    machine2/
      etc/
        passwd
        HOSTNAME
    machine1/
      etc/
        passwd
        HOSTNAME
  tags/
     tag-1/
  branches/
     branch-1/</pre> <h2>Other notes</h2> <h3>1</h3>
<p>Conflicts should not be automatically merged. If two or more trees bring the same file, the file from the <i>highest</i> tree wins - this way you always know the file data on your machines. It's better if a single software doesn't work, compared to a machine that no longer boots or is no longer accessible (eg. by SSH)).</p>
<p>So keep your base installation at highest priority, and you've got good chances that you won't loose control in case of conflicting files.</p> <h3>2</h3>
<p>If you don't know which files are different in your installs,</p>
<ul> <li>install two machines,</li> <li>commit the first into fsvs,</li> <li>do a <b>sync-repos</b> on the second,</li> <li>and look at the <b>status</b> output.</li>
</ul> <h3>3</h3>
<p>As debian includes FSVS in the near future, it could be included on the next KNOPPIX, too!</p>
<p>Until then you'd need a custom boot CD, or copy the absolute minimum of files to the harddisk before recovery.</p>
<p>There's a utility svntar<b> available; it allows you to take a snapshot of a subversion repository directly into a </b>.tar -file, which you can easily export to destination machine. (Yes, it knows about the meta-data properties FSVS uses, and stores them into the archive.)</p> <h3>4</h3>
<p>Why no file merging? Because all real differences are in the per-machine files -- the files that are in the base<b> repository are changed only on a single machine, and so there's an unidirectional flow.</b></p>
<p>BTW, how would you merge your binaries, eg. /bin/ls<b>?</b></p> <h2>Feedback</h2>
<p>If you've got any questions, ideas, wishes or other feedback, please tell us in the mailing list users [at] fsvs.tigris.org<b>.</b></p>
<p>Thank you!</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for fsvs from the source code.</p>
