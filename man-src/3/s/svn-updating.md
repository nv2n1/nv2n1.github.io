---
title: "SVN::UPDATING(3)"
name: "svn-updating"
section: "3"
letter: "s"
url: "/docs/linux/man/3-svn-updating/"
description: "UPDATING"
---

<p>UPDATING</p> <h2>SYNOPSIS</h2>
<pre><code>Notes on updating from previous versions of SVN::Web</code></pre><h2>WARNING</h2>
<p>This is out of date for 0.60</p> <h2>DESCRIPTION</h2>
<p>If you have not modified the supplied template files the update can be carried out by:</p>
<dl> 
<dt>1.</dt> 
<dd>Backing up your existing <i>config.yaml</i> file.</dd> 
<dt>2.</dt> 
<dd>Removing all the files in your current &quot;svnweb&quot; directory.</dd> 
<dt>3.</dt> 
<dd>Running &quot;svnweb-install&quot; from this distribution. This will copy the new templates, as well as creating a new <i>config.yaml</i>.</dd> 
<dt>4.</dt> 
<dd>Restoring the <i>config.yaml</i> that you backed up in step 1, and making any changes, as described below.</dd>
</dl>
<p>If you have made local modifications then the following information should help you merge the changes in this version in to your modified files.</p> <h3>0.52 to 0.53</h3>
<ul> <li>Update the &quot;version&quot; key in your configuration file to 0.53.</li> <li>Subversion paths are now escaped by SVN::Web before being passed to the templates, resulting in a change to every template that contains a path. In general, this means that where previously you would write:  <pre>  [% path | uri | html %]
    </pre> <p>in a template, now you can just write</p>  <pre>  [% path %]
    </pre> <p>If you do not re-run &quot;svnweb-install&quot; when you upgrade to this version you <b>must</b> update the templates by hand.</p> </li>
</ul> <h3>0.51 to 0.52</h3>
<dl> 
<dt>•</dt> 
<dd>Update the &quot;version&quot; key in your configuration file to 0.52.</dd>
</dl> <h3>0.50 to 0.51</h3>
<dl> 
<dt>•</dt> 
<dd>Update the &quot;version&quot; key in your configuration file to 0.51.</dd>
</dl> <h3>0.49 to 0.50</h3>
<ul> <li>The configuration file must now contain a &quot;version&quot; key, the value of which must match the SVN::Web version. If it is not present, or does not match, SVN::Web will die(), and generate an appropriate error in the logs. <p>Add this line:</p>  <pre>  version: 0.50
    </pre> <p>to <i>config.yaml</i>, after making sure that you have updated the configuration file to contain all the necessary new directives.</p> </li> <li>There are many new configuration options for actions. Either run &quot;svnweb-install&quot;, as advised above, or view the documentation for each action, which has been updated to show the new entries that should be placed in <i>config.yaml</i> for the action. <p>This change has also affected all the action templates save for <i>list</i> and <i>rss</i>. There is a new <i>Template/trac/_action_menu</i> template.</p> </li> <li>SVN::Web::Blame has been added, with an associated <i>Template/trac/blame</i> template.</li> <li>Diff generation has changed, resulting in changes to <i>Template/trac/diff</i> and <i>Template/trac/revision</i>. There is a new <i>Template/trac/_diff</i> template.</li> <li>The <i>Template/trac/log</i> template has changed to support paging through results and changing how many results are displayed per page.</li> <li>The <i>Template/trac/rss</i> template has changed to wrap the contents of the &lt;description&gt; element in a CDATA marker.</li> <li>The <i>I18N/en.po</i> localisation file contains several new and updated entries.</li>
</ul> <h3>0.48 to 0.49</h3>
<ul> <li><i>Template/trac/header</i>, <i>Template/trac/browse</i>, <i>Template/trac/log</i>, <i>Template/trav/view</i>, and <i>Style/trac/browser.css</i> have been updated for HTML compliance.</li> <li><i>Template/trac/diff</i> no longer uses the CGI module to retrieve the current URL.</li>
</ul> <h3>0.47 to 0.48</h3>
<ul> <li><i>I18N/fr.po</i> has a small update. The diff is at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/fr.po?rev1=958;rev2=959&gt;.</li> <li><i>I18N/en.po</i> has a small update. The diff is at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/en.po?rev1=972;rev2=973&gt;.</li> <li><i>I18N/zh_cn.po</i> has a small update. The diff is at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/zh_cn.po?rev1=898;rev2=899&gt;.</li> <li>There have been several changes to the templates to support new RSS feeds and the new timedate formatting options. <p>The diffs are:</p> </li>
</ul> <dl> 
<dt><i>trac/browse</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/browse?revs=977&amp;revs=881&gt;</dd> 
<dt><i>trac/diff</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/diff?rev1=894;rev2=895&gt;</dd> 
<dt><i>trac/header</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/header?revs=977&amp;revs=959&gt;</dd> 
<dt><i>trac/list</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/list?rev1=894;rev2=895&gt;</dd> 
<dt><i>trac/log</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/log?revs=975&amp;revs=891&gt;</dd> 
<dt><i>trac/revision</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/revision?revs=895&amp;revs=890&gt;</dd> 
<dt><i>trac/view</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/view?revs=977&amp;revs=891&gt;</dd> 
<dt><i>trac/x</i></dt> 
<dd>&lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/x?rev1=894;rev2=895&gt;</dd>
</dl> <p>In addition, there is a new <i>trac/rss</i> template, and a new <i>Style/trac/feed-icon-16x16.png</i>, both of which must be copied in to place.</p> <dl> 
<dt>•</dt> 
<dd><i>Style/trac/browser.css</i> contains changes to support the new language selection box. The diff is at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Style/trac/browser.css?rev1=958;rev2=959&gt;.</dd>
</dl> <h3>0.46 to 0.47</h3>
<ul> <li><i>I18N/en.po</i> contains changes relating to caching and bug fixes. The diffs for these changes are at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/en.po?rev1=863;rev2=864&gt; and &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/en.po?rev1=879;rev2=880&gt;.</li> <li>All of the <i>trac/</i> templates have been updated to URI escape paths and filenames in appropriate places. The revisions showing these changes are &lt;http://jc.ngo.org.uk/svnweb/jc/revision/?rev=879&gt; and &lt;http://jc.ngo.org.uk/svnweb/jc/revision/?rev=881&gt;.</li> <li><i>trac/header</i> and <i>trac/log</i> have been updated to use the &quot;at_head&quot; variable. The revision with the change is &lt;http://jc.ngo.org.uk/svnweb/jc/revision/?rev=871&gt;.</li>
</ul> <h3>0.45 to 0.46</h3>
<p>This was a bug fix release, with no changes to the templates, localisation, or configuration files.</p> <h3>0.44 to 0.45</h3>
<p>This was a bug fix release, with no changes to the templates, localisation, or configuration files.</p> <h3>0.43 to 0.44</h3>
<p>If you have not modified the supplied templates and localisation files the update can be carried out by:</p>
<dl> 
<dt>1.</dt> 
<dd>Backing up your existing <i>config.yaml</i> file.</dd> 
<dt>2.</dt> 
<dd>Removing all the files in your current &quot;svnweb&quot; directory.</dd> 
<dt>3.</dt> 
<dd>Running &quot;svnweb-install&quot; from this distribution. This will copy the new templates and localisation files, as well as creating a new <i>config.yaml</i>.</dd> 
<dt>4.</dt> 
<dd>Restoring the <i>config.yaml</i> that you backed up in step 1.</dd>
</dl>
<p>If you have made local modifications then the following information should help you merge the changes in this version in to your modified files.</p>
<ul> <li>The <i>trac/log</i> template has been changed to remove some output from comments. Although this output was never seen, generating it used CPU and memory. This was especially apparent on changes that affected many files. Using the new <i>trac/log</i> template (or merging the change in by hand) will speed up log browsing. <p>The diff for these changes is at &lt;http://jc.ngo.org.uk/svnweb/jc/revision/?rev=793&gt;.</p> </li> <li><i>I18N/en.po</i> has been updated with a new error message when an invalid revision number is specified. <p>The diff for these changes is at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/en.po?revs=794&amp;revs=788&gt;.</p> </li> <li><i>I18N/en.po</i> and <i>trac/browse</i> have been updated to show a file's age, relative to the last commit that affected it. <p>The diffs for these changes are at &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/I18N/en.po?revs=788&amp;revs=719&gt; and &lt;http://jc.ngo.org.uk/svnweb/jc/diff/nik/CPAN/SVN-Web/trunk/lib/SVN/Web/Template/trac/browse?revs=788&amp;revs=553&gt;.</p> </li>
</ul> <h3>0.42 to 0.43</h3>
<ul> <li>The <i>en.po</i> localisation file and <i>diff</i> template have been changed to support viewing plain text diffs. Either copy the supplied files over your copies, or merge the changes in by hand if you are using your own templates. <p>The diff for these changes is at &lt;http://jc.ngo.org.uk/svnweb/jc/revision/?rev=719&gt;.</p> </li> <li>SVN::Web::Revision has a new option controlling whether or not diffs are shown when viewing a revision. To support it the <i>revision</i> template has changed. Either copy the supplied template over your copy, or merge the changes by hand if you are using your own template. <p>The diff for this change is at &lt;http://jc.ngo.org.uk/svnweb/jc/revision?rev=721&gt;.</p> </li> <li>The templates <i>trac/trac.css</i> and <i>trac/code.css</i> have been changed to remove references to images that are not shipped in this distribution. This will stop web browsers requesting them, and keeps &quot;svnweb-server&quot; quiet. It's not essential that you update your copies accordingly, but it doesn't hurt either. <p>The diff for this change is at &lt;http://jc.ngo.org.uk/svnweb/jc/revision?rev=764&gt;.</p> </li>
</ul> <h3>0.41 to 0.42</h3>
<ul> <li>The format for specifying actions in the configuration file has changed. In addition, there are no longer any default actions -- any actions not specified in the configuration file will be ignored. <p>To retain existing functionality you must ensure that the following appears in <i>config.yaml</i>.</p>  <pre>  actions:
    browse:
      class: SVN::Web::Browse
    checkout:
      class: SVN::Web::Checkout
    diff:
      class: SVN::Web::Diff
    list:
      class: SVN::Web::List
    log:
      class: SVN::Web::Log
    revision:
      class: SVN::Web::Revision
    rss:
      class: SVN::Web::RSS
    view:
      class: SVN::Web::View
    </pre> </li> <li>There have been several changes to the <i>trac</i> templates. If you have made any local modifications then you will need to merge your changes in to the new templates.</li> <li>Use of the &quot;templatedir&quot; configuration directive is now deprecated. You should use &quot;templatedirs&quot; instead. This is to support third party actions that supply their own templates in different directories. <p>&quot;templatedir&quot; in the configuration file will continue to work, but you should change existing entries of the form:</p>  <pre>  templatedir: '/path/to/directory'
    </pre> <p>to this form:</p>  <pre>  templatedirs:
    - '/path/to/directory'
    </pre> <p>A configuration file that specifies both &quot;templatedir&quot; and &quot;templatedirs&quot; will generate an exception when anyone browses the repository.</p> </li>
</ul> <h3>0.40 to 0.41</h3>
<p>After installing the new module you should copy <i>lib/Templates/trac/header</i> to <i>&lt;dir&gt;/template/trac/header</i>, where <i>&lt;dir&gt;</i> is the directory in which you ran &quot;svnweb-install&quot;.</p> <h3>Anything &lt; 0.40 to 0.40</h3>
<p>The 0.40 release includes sweeping changes to the templates, as well as additional functionality and configuration directives. See <i>CHANGES</i> for details.</p>
<p>The simplest approach is to backup your existing <i>config.yaml</i> and then re-run &quot;svnweb-install&quot;. This will generate a new <i>config.yaml</i> and copy over the new templates and other files.</p>
<p>It should be easy to migrate your old configuration directives to the new configuration file.</p>
