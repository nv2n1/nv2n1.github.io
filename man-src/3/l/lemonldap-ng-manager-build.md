---
title: "Lemonldap::NG::Manager::Build(3)"
name: "lemonldap-ng-manager-build"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lemonldap-ng-manager-build/"
description: "Lemonldap::NG::Manager::Build – Static files generator of Lemonldap::NG Web-SSO system."
---

<p>Lemonldap::NG::Manager::Build – Static files generator of Lemonldap::NG Web-SSO system.</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lemonldap::NG::Manager::Build;
  Lemonldap::NG::Manager::Build-&gt;run(
    structFile            =&gt; "site/htdocs/static/struct.json",
    confTreeFile          =&gt; "site/htdocs/static/js/conftree.js",
    managerConstantsFile  =&gt; "lib/Lemonldap/NG/Common/Conf/ReConstants.pm",
    managerAttributesFile =&gt; 'lib/Lemonldap/NG/Manager/Attributes.pm',
    defaultValuesFile     =&gt; "lib/Lemonldap/NG/Common/Conf/DefaultValues.pm",
    firstLmConfFile       =&gt; "_example/conf/lmConf-1.json",
    reverseTreeFile       =&gt; "site/htdocs/static/reverseTree.json",
  );</code></pre><h2>DESCRIPTION</h2>
<p>Lemonldap::NG::Manager::Build is only used to build javascript files and Lemonldap::NG constants Perl files. It must be launched after each change.</p> <h3>DEVELOPER CORNER</h3>
<p>To add a new parameter, you have to:</p>
<dl> 
<dt>declare it in Manager/Build/Attributes.pm;</dt> 
 
<dt>declare its position in the tree in Manager/Build/Tree.pm (or Manager/Build/CTrees.pm for complex nodes);</dt> 
 
<dt>refresh files by using this (or launch any build makefile target at the root of the Lemonldap::NG project sources).</dt> 

</dl>
<p>See below for details.</p>
<p><i>Files generated</i></p>
<p>`scripts/jsongenerator.pl` file uses Lemonldap::NG::Manager::Build::Attributes, Lemonldap::NG::Manager::Build::Tree and Lemonldap::NG::Manager::Build::CTrees to generate</p>
<dl> 
<dt>`site/htdocs/static/struct.json`:</dt> 
<dd>Main file containing the tree view;</dd> 
<dt>`site/htdocs/static/js/conftree.js`:</dt> 
<dd>generates Virtualhosts, SAML and OpenID-Connect partners sub-trees;</dd> 
<dt>`site/htdocs/static/reverseTree.json`:</dt> 
<dd>map used by manager diff to find attribute position in the tree;</dd> 
<dt>`Lemonldap::NG::Manager::Constants`:</dt> 
<dd>constants used by all Perl manager components;</dd> 
<dt>`Lemonldap::NG::Common::Conf::DefaultValues`:</dt> 
<dd>constants used to read configuration;</dd> 
<dt>`Lemonldap::NG::Manager::Attributes`:</dt> 
<dd>parameters attributes used by the manager during configuration upload;</dd> 
<dt>lmConf-1.json:</dt> 
<dd>first configuration in file format;</dd>
</dl>
<p><i>Attribute declaration</i></p>
<p>set your new attribute as a key of <b>attributes()</b> function that points to a hash ref containing:</p>
<dl> 
<dt>type (required):</dt> 
<dd>content type must be declared in sub <b>types()</b> in the same file (except if attribute embeds its own tests) and must match to a form stored in static/forms/ directory;</dd> 
<dt>help (optional):</dt> 
<dd>Relative HTML path to help page (relative to /doc/pages/documentation/&lt;version&gt;/);</dd> 
<dt>default (recommended):</dt> 
<dd>default value to set if not defined;</dd> 
<dt>select (optional):</dt> 
<dd>required only if type is `select`. In this case, it must contain an array of { k =&gt; &lt;keyName&gt;, v =&gt; &lt;display name&gt; } hashref</dd> 
<dt>documentation (recommended):</dt> 
<dd>some words for other developers</dd> 
<dt>test (optional):</dt> 
<dd>if test is not defined for this type or if test must be more restrictive, set here a regular expression or a subroutine. Arguments passed to subroutine are (keyValue, newConf, currentKey). It returns 2 arguments: a boolean result and a message (if non empty message will be displayed as warning or error depending of result);</dd> 
<dt>msgFail (optional):</dt> 
<dd>for regexp based tests, message to display in case of error. Words to translate have to be written as so: __toTranslate__;</dd> 
<dt>keyTest (optional):</dt> 
<dd>for keys/values attributes, test to be applied on key;</dd> 
<dt>keyMsgFail (optional):</dt> 
<dd>for regexp based key tests, same as msgFail for keys test;</dd>
</dl>
<p>If you want to declare a new type, you have to declare following properties:</p>
<dl> 
<dt>test, msgFail, keyTest, keyMsgFail as shown above,</dt> 
 
<dt>form: form to use if it doesn't have the same name.</dt> 

</dl>
<p><i>Tree location</i></p>
<p>The tree is now very simple: it contains nodes and leaves. Leaves are designed only by their attribute name. All description must be done in the file described above. Nodes are array member designed as this:</p>

<pre>  {
    title =&gt; 'titleToTranslate',
    help  =&gt; 'helpUrl',
    form  =&gt; 'relativeUrl',
    nodes =&gt; [
      ... nodes or leaf ...
    ]
  }
</pre>
<p>Explanations:</p>
<dl> 
<dt>title (required):</dt> 
<dd>it must contain an entry of static/languages/lang.json</dd> 
<dt>help (recommended):</dt> 
<dd>as above, the relative HTML path to the help page (relative to /doc/pages/documentation/&lt;version&gt;/);</dd> 
<dt>form (optional):</dt> 
<dd>the name of a static/forms/&lt;name&gt;.html file</dd> 
<dt>nodes:</dt> 
<dd>array of sub nodes and leaf attached to this node</dd> 
<dt>group:</dt> 
<dd>must never be used in conjunction with nodes. Array of leaves only to be displayed in the same form</dd> 
<dt>nodes_cond:</dt> 
<dd>array of sub nodes that will be displayed with a filter. Not yet documented here, see the source code of site/htdocs/static/js/filterFunctions.js.</dd> 
<dt>nodes_filter:</dt> 
<dd>filter entry in site/htdocs/static/js/filterFunctions.js for the same feature.</dd>
</dl> <h2>SEE ALSO</h2>
<p>&lt;http://lemonldap-ng.org/&gt;</p> <h2>AUTHORS</h2>
<dl> 
<dt>LemonLDAP::NG team &lt;http://lemonldap-ng.org/team&gt;</dt> 

</dl> <h2>BUG REPORT</h2>
<p>Use OW2 system to report bug or ask for features: &lt;https://gitlab.ow2.org/lemonldap-ng/lemonldap-ng/issues&gt;</p>
<p>Note that if you want to post a ticket for a conf upload problem, please see Lemonldap::NG::Manager::Conf::Parser before.</p> <h2>DOWNLOAD</h2>
<p>Lemonldap::NG is available at &lt;https://lemonldap-ng.org/download&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>See COPYING file for details.</p>
<p>This library is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
