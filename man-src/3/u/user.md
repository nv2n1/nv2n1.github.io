---
title: "user(3)"
name: "user"
section: "3"
letter: "u"
url: "/docs/linux/man/3-user/"
description: "FBB::User – Provides the /etc/passwd info of the current user"
---

<p>FBB::User – Provides the <i>/etc/passwd</i> info of the current user</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bobcat/user&gt;
Linking option: -lbobcat</code></pre><h2>DESCRIPTION</h2>
<p>This class retrieves the information of the current user from the information in <i>/etc/passwd</i>. The class is a simple wrapper class around the <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3) function.</p> <h2>NAMESPACE</h2>
<p><b>FBB</b> <br/> All constructors, members, operators and manipulators, mentioned in this man-page, are defined in the namespace <b>FBB</b>.</p> <h2>INHERITS FROM</h2>
<p>-</p> <h2>CONSTRUCTORS</h2>
<dl> 
<dt>o</dt> 
<dd><b>User()</b>: <br/> The default constructor determines the current user’s data. This constructor throws an <i>Exception</i> exception if it did not properly complete because the current user name could not be found in <i>/etc/passwd</i>.</dd> 
<dt>o</dt> 
<dd><b>User(size_t uid)</b>: <br/> The data of the user whose user-id is <i>uid</i> are determined. If the data could not be found an <i>Exception</i> is thrown.</dd> 
<dt>o</dt> 
<dd><b>User(std::string const &amp;name)</b>: <br/> The data of the user whose user-name is <i>name</i> are determined. If the data could not be found an <i>Exception</i> is thrown.  </dd>
</dl>
<p>Copy and move constructors (and assignment operators) are available.</p> <h2>MEMBER FUNCTIONS</h2>
<dl> 
<dt>o</dt> 
<dd><b>size_t eGroupid() const</b>: <br/> Returns the user’s <i>effective</i> group-id.</dd> 
<dt>o</dt> 
<dd><b>size_t eUserid() const</b>: <br/> Returns the user’s <i>effective</i> user-id.</dd> 
<dt>o</dt> 
<dd><b>size_t groupid() const</b>: <br/> Returns the user’s group-id.</dd> 
<dt>o</dt> 
<dd><b>std::string homedir() const</b>: <br/> Returns the user’s home directory (including a trailing <i>/</i>).</dd> 
<dt>o</dt> 
<dd><b>bool inGroup(size_t gid, bool useEffective = true) const</b>: <br/> Returns <i>true</i> if the current user is a member of group <i>gid</i>, otherwise <i>false</i> is returned. The user’s effective group id is also checked if <i>useEffective</i> is specified as <i>true</i> (which is provided as default function argument).</dd> 
<dt>o</dt> 
<dd><b>std::string name() const</b>: <br/> Returns the user’s user-name.</dd> 
<dt>o</dt> 
<dd><b>std::string password() const</b>: <br/> Returns the user’s encrypted password. But see also the <b>BUGS</b> section.</dd> 
<dt>o</dt> 
<dd><b>std::string realname() const</b>: <br/> Returns the user’s real name, as listed in the <i>/etc/passwd</i>’s <i>gecos</i> field.</dd> 
<dt>o</dt> 
<dd><b>std::string shell() const</b>: <br/> Returns the user’s shell.</dd> 
<dt>o</dt> 
<dd><b>size_t userid() const</b>: <br/> Returns the user’s user-id.  </dd>
</dl> <h2>EXAMPLE</h2>
<pre>#include &lt;bobcat/user&gt;
#include &lt;iostream&gt;
using namespace std;
using namespace FBB;
int main()
{
    User  user;
    cout &lt;&lt; &quot;\n&quot;
        &quot;name       : &quot; &lt;&lt; user.name()      &lt;&lt; &quot;\n&quot; &lt;&lt;
        &quot;password   : &quot; &lt;&lt; user.password()  &lt;&lt; &quot;\n&quot; &lt;&lt;
        &quot;user id    : &quot; &lt;&lt; user.userid()    &lt;&lt; &quot;\n&quot; &lt;&lt;
        &quot;group id   : &quot; &lt;&lt; user.groupid()   &lt;&lt; &quot;\n&quot; &lt;&lt;
        &quot;real name  : &quot; &lt;&lt; user.realname()  &lt;&lt; &quot;\n&quot; &lt;&lt;
        &quot;home dir   : &quot; &lt;&lt; user.homedir()   &lt;&lt; &quot;\n&quot; &lt;&lt;
        &quot;shell      : &quot; &lt;&lt; user.shell()     &lt;&lt; &quot;\n&quot; &lt;&lt; endl;
}
</pre>
 <h2>FILES</h2>
<p><i>bobcat/user</i> - defines the class interface</p> <h2>SEE ALSO</h2>
<p><b>bobcat</b>(7), <b><a href="/docs/linux/man/3-getpwent/">getpwent</a></b>(3)</p> <h2>BUGS</h2>
<p>If the user is a member of multiple groups, only the group id listed in <i>/etc/passwd</i> is returned by <b>groupid()</b>.</p>
<p>If shadow passwording is used, the string returned by <b>password()</b> will probably not contain the encrypted password.</p> <h2>BOBCAT PROJECT FILES</h2>
<dl> 
<dt>o</dt> 
<dd><i>https://fbb-git.gitlab.io/bobcat/</i>: gitlab project page;  </dd>
</dl>
<p>Debian Bobcat project files:</p>
<dl> 
<dt>o</dt> 
<dd><i>libbobcat6</i>: debian package containing the shared library, changelog and copyright note;</dd> 
<dt>o</dt> 
<dd><i>libbobcat-dev</i>: debian package containing the static library, headers, manual pages, and developer info;  </dd>
</dl> <h2>BOBCAT</h2>
<p>Bobcat is an acronym of `Brokken’s Own Base Classes And Templates’.</p> <h2>COPYRIGHT</h2>
<p>This is free software, distributed under the terms of the GNU General Public License (GPL).</p> <h2>AUTHOR</h2>
<p>Frank B. Brokken (<b>f.b.brokken@rug.nl</b>).</p>
