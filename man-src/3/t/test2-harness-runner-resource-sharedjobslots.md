---
title: "Test2::Harness::Runner::Resource::SharedJobSlots(3)"
name: "test2-harness-runner-resource-sharedjobslots"
section: "3"
letter: "t"
url: "/docs/linux/man/3-test2-harness-runner-resource-sharedjobslots/"
description: "Test2::Harness::Runner::Resource::SharedJobSlots – limit the job count (-j) per machine"
---

<p>Test2::Harness::Runner::Resource::SharedJobSlots – limit the job count (-j) per machine</p> <h2>SYNOPSIS</h2>
<p>This synopsis is not about using this in code, but rather how to use it on the command line.</p><p>In order to use SharedJobSlots you must ether create the ".sharedjobslots.yml" file, or provide the "--shared-jobs-config PATH" argument on the command line. The "PATH" must be a path to a yaml file with configuration specifications for job sharing.</p><h2>CONFIG FILE</h2>
<p>Config files for shared slots must be yaml file, they must also be parsable by YAML::Tiny, which implements a subset of yaml.</p>
<p>Here is an example config file:</p>

<pre>    ---
    DEFAULT:
      state_file: /tmp/yath-slot-state
      max_slots:  8
      max_slots_per_job: 2
      max_slots_per_run: 6
    myhostname:
      state_file: /tmp/myhostname-slot-state
      max_slots:  16
      max_slots_per_job: 4
      max_slots_per_run: 12
</pre> <h3>TOP LEVEL KEYS (HOSTNAMES)</h3>
<p>All top level keys are hostnames. When the config is read the settings for the current hostname will be used. If the hostname is not defined then the &quot;DEFAULT&quot; host will be read. If there is no &quot;DEFAULT&quot; host defined an exception will be thrown.</p> <h3>CONFIG OPTIONS</h3>
<p>Each option must be specified under a hostname, none of these are valid on their own.</p>
<dl> 
<dt>state_file: /path/to/shared/state/file</dt> 
<dd><b>REQUIRED</b> <p>This specifies the path to the shared state file. All yath processes by all users who are sharing slots need read+write access to this file.</p> </dd> 
<dt>state_umask: 0007</dt> 
<dd>Defaults to 0007. Used to set the umask of the state file as well as the lock file.</dd> 
<dt>max_slots: 8</dt> 
<dd>Max slots system-wide for all users to share.</dd> 
<dt>max_slots_per_run: 4</dt> 
<dd>Max slots a specific test run can use.</dd> 
<dt>min_slots_per_run: 0</dt> 
<dd>Minimum slots per run. <p>Set this if you want to make sure that all runs get at least N slots, <b>EVEN IF IT MEANS GOING OVER THE SYSTEM-WIDE MAXIMUM!</b>.</p> <p>This defaults to 0.</p> </dd> 
<dt>max_slots_per_job: 2</dt> 
<dd>Max slots a specific test job (test file) can use.</dd> 
<dt>default_slots_per_run: 4</dt> 
<dd>If the user does not specify a number of slots, use this as the default.</dd> 
<dt>default_slots_per_job: 2</dt> 
<dd>If the user does not specify a number of job slots, use this as the default.</dd> 
<dt>algorithm: fair</dt> 
 
<dt>algorithm: first</dt> 
 
<dt>algorithm: Fully::Qualified::Module::function_name</dt> 
<dd>Algorithm to use when assigning slots. 'fair' is the default.</dd>
</dl>
<p><i>ALGORITHMS</i></p>
<p>These are algorithms that are used to decide which test runs get which slots.</p>
<dl> 
<dt>fair</dt> 
<dd><b>DEFAULT</b> <p>This algorithm tries to balance slots so that all runs share an equal fraction of available slots. If there are not enough slots to go around then priority goes to oldest runs, followed by oldest requests.</p> </dd> 
<dt>first</dt> 
<dd>Priority goes to the oldest run, followed by the next oldest, etc. If the run age is not sufficient to sort requests this will fall back to 'fair'. <p>This is mainly useful for CI systems or batched test boxes. This will give priority to the first test run started, so additional test runs will not consume slots the first run wants to use, but if the first run is winding down and does not need all the slots, the second test run can start using only the spare slots.</p> <p>Use this with ordered test runs where you do not want a purely serial run order.</p> </dd> 
<dt>Fully::Qualified::Module::function_name</dt> 
<dd>You can specify custom algorithms by giving fully qualified subroutine names.</dd>
</dl>
<p>Example custom algorithm:</p>

<pre>    sub custom_sort {
        my ($state_object, $state_data, $a, $b) = @_;
        return 1 if a_should_come_first($a, $b);
        return -1 if b_should_come_first($a, $b);
        return 0 if both_have_same_priority($a, $b);
        # *shrug*
        return 0;
    }
</pre>
<p>Ultimately this is used in a sort() call, usual rules apply, return should be 1, 0, or -1. $a and $b are the 2 items being compared. $state_object is an instance of &quot;Test2::Harness::Runner::Resource::SharedJobSlots::State&quot;. $state_data is a hashref like you get from &quot;$state_object-&gt;state()&quot; which is useful if you want to know how many slots each runner is using for a 'fair' style algorth.</p>
<p>Take a look at the &quot;request_sort_XXX&quot; methods on &quot;Test2::Harness::Runner::Resource::SharedJobSlots::State&quot; which implement the 3 original sorting methods.</p> <h2>SOURCE</h2>
<p>The source code repository for Test2-Harness can be found at <i>http://github.com/Test-More/Test2-Harness/</i>.</p> <h2>MAINTAINERS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>AUTHORS</h2>
<dl> 
<dt>Chad Granum &lt;exodist@cpan.org&gt;</dt> 

</dl> <h2>COPYRIGHT</h2>
<p>Copyright 2022 Chad Granum &lt;exodist7@gmail.com&gt;.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
<p>See <i>http://dev.perl.org/licenses/</i></p>
