---
title: "Math::GSL::SF(3)"
name: "math-gsl-sf"
section: "3"
letter: "m"
url: "/docs/linux/man/3-math-gsl-sf/"
description: "Math::GSL::SF – Special Functions"
---

<p>Math::GSL::SF – Special Functions</p> <h2>SYNOPSIS</h2>
<pre><code>    use Math::GSL::SF qw/:all/;</code></pre><h2>DESCRIPTION</h2>
<p>This module contains a data structure named gsl_sf_result. To create a new one use</p>

<pre>    $r = Math::GSL::SF::gsl_sf_result_struct-&gt;new;
</pre>
<p>You can then access the elements of the structure in this way :</p>

<pre>    my $val   = $r-&gt;{val};
    my $error = $r-&gt;{err};
</pre>
<p>Here is a list of all included functions:</p>
<dl> 
<dt>&quot;gsl_sf_airy_Ai_e($x, $mode)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Ai($x, $mode, $result)&quot;</dt> 
<dd> <pre> These routines compute the Airy function Ai($x) with an accuracy specified by $mode. $mode should be $GSL_PREC_DOUBLE, $GSL_PREC_SINGLE or $GSL_PREC_APPROX. $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_airy_Bi_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Bi($x, $mode)&quot;</dt> 
<dd> <pre> These routines compute the Airy function Bi($x) with an accuracy specified by $mode. $mode should be $GSL_PREC_DOUBLE, $GSL_PREC_SINGLE or $GSL_PREC_APPROX. $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_airy_Ai_scaled_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Ai_scaled($x, $mode)&quot;</dt> 
<dd> <pre> These routines compute a scaled version of the Airy function S_A($x) Ai($x). For $x&gt;0 the scaling factor S_A($x) is \exp(+(2/3) $x**(3/2)), and is 1 for $x&lt;0. $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_airy_Bi_scaled_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Bi_scaled($x, $mode)&quot;</dt> 
<dd> <pre> These routines compute a scaled version of the Airy function S_B($x) Bi($x). For $x&gt;0 the scaling factor S_B($x) is exp(-(2/3) $x**(3/2)), and is 1 for $x&lt;0. $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_airy_Ai_deriv_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Ai_deriv($x, $mode)&quot;</dt> 
<dd> <pre> These routines compute the Airy function derivative Ai'($x) with an accuracy specified by $mode. $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_airy_Bi_deriv_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Bi_deriv($x, $mode)&quot;</dt> 
<dd>These routines compute the Airy function derivative Bi'($x) with an accuracy specified by $mode. $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_airy_Ai_deriv_scaled_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Ai_deriv_scaled($x, $mode)&quot;</dt> 
<dd>These routines compute the scaled Airy function derivative S_A(x) Ai'(x). For x&gt;0 the scaling factor S_A(x) is \exp(+(2/3) x^(3/2)), and is 1 for x&lt;0. $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_airy_Bi_deriv_scaled_e($x, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_airy_Bi_deriv_scaled($x, $mode)&quot;</dt> 
<dd>These routines compute the scaled Airy function derivative S_B(x) Bi'(x). For x&gt;0 the scaling factor S_B(x) is exp(-(2/3) x^(3/2)), and is 1 for x&lt;0. $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_airy_zero_Ai_e($s, $result)&quot;</dt> 
 
<dt>gsl_sf_airy_zero_Ai($s)</dt> 
<dd>These routines compute the location of the s-th zero of the Airy function Ai($x). $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_airy_zero_Bi_e($s, $result)&quot;</dt> 
 
<dt>gsl_sf_airy_zero_Bi($s)</dt> 
<dd>These routines compute the location of the s-th zero of the Airy function Bi($x). $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_airy_zero_Ai_deriv_e($s, $result)&quot;</dt> 
 
<dt>gsl_sf_airy_zero_Ai_deriv($s)</dt> 
<dd>These routines compute the location of the s-th zero of the Airy function derivative Ai'(x). $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_airy_zero_Bi_deriv_e($s, $result)&quot;</dt> 
 
<dt>gsl_sf_airy_zero_Bi_deriv($s)</dt> 
<dd> <pre> These routines compute the location of the s-th zero of the Airy function derivative Bi'(x). $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_bessel_J0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_J0($x)</dt> 
<dd>These routines compute the regular cylindrical Bessel function of zeroth order, J_0($x). $result is a gsl_sf_result structure.</dd> 
<dt>&quot;gsl_sf_bessel_J1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_J1($x)</dt> 
<dd> <pre> These routines compute the regular cylindrical Bessel function of first order, J_1($x). $result is a gsl_sf_result structure.
    </pre> </dd> 
<dt>&quot;gsl_sf_bessel_Jn_e($n, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Jn($n, $x)&quot;</dt> 
<dd>These routines compute the regular cylindrical Bessel function of order n, J_n($x).</dd> 
<dt>&quot;gsl_sf_bessel_Jn_array($nmin, $nmax, $x)&quot;</dt> 
<dd>This routine computes the values of the regular cylindrical Bessel functions J_n($x) for n from $nmin to $nmax inclusive, returning the results in an array reference. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_Y0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_Y0($x)</dt> 
<dd> <pre> These routines compute the irregular spherical Bessel function of zeroth order, y_0(x) = -\cos(x)/x.
    </pre> </dd> 
<dt>&quot;gsl_sf_bessel_Y1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_Y1($x)</dt> 
<dd>These routines compute the irregular spherical Bessel function of first order, y_1(x) = -(\cos(x)/x + \sin(x))/x.</dd> 
<dt>&quot;gsl_sf_bessel_Yn_e&quot;($n, $x, $result)</dt> 
 
<dt>&quot;gsl_sf_bessel_Yn($n, $x)&quot;</dt> 
<dd>These routines compute the irregular cylindrical Bessel function of order $n, Y_n(x), for x&gt;0.</dd> 
<dt>&quot;gsl_sf_bessel_Yn_array($nmin, $nmax, $x)&quot;</dt> 
<dd>This routine computes the values of the irregular cylindrical Bessel functions Y_n(x) for n from $nmin to $nmax inclusive, returning the results in an array reference. The domain of the function is $x&gt;0. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_I0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_I0($x)</dt> 
<dd>These routines compute the regular modified cylindrical Bessel function of zeroth order, I_0(x).</dd> 
<dt>&quot;gsl_sf_bessel_I1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_I1($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_In_e($n, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_In($n, $x)&quot;</dt> 
<dd>These routines compute the regular modified cylindrical Bessel function of order $n, I_n(x).</dd> 
<dt>&quot;gsl_sf_bessel_In_array($nmin, $nmax, $x)&quot;</dt> 
<dd>This routine computes the values of the regular modified cylindrical Bessel functions I_n(x) for n from $nmin to $nmax inclusive, returning the results in an array reference. The start of the range nmin must be positive or zero. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_I0_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_I0_scaled($x)</dt> 
<dd>These routines compute the scaled regular modified cylindrical Bessel function of zeroth order \exp(-|x|) I_0(x).</dd> 
<dt>&quot;gsl_sf_bessel_I1_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_I1_scaled($x)</dt> 
<dd>These routines compute the scaled regular modified cylindrical Bessel function of first order \exp(-|x|) I_1(x).</dd> 
<dt>&quot;gsl_sf_bessel_In_scaled_e($n, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_In_scaled($n, $x)&quot;</dt> 
<dd>These routines compute the scaled regular modified cylindrical Bessel function of order $n, \exp(-|x|) I_n(x)</dd> 
<dt>&quot;gsl_sf_bessel_In_scaled_array($nmin, $nmax, $x)&quot;</dt> 
<dd>This routine computes the values of the scaled regular cylindrical Bessel functions exp(-|$x|) I_n($x) for n from $nmin to $nmax inclusive, returning the results in an array reference. The start of the range nmin must be positive or zero. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_K0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_K0($x)</dt> 
<dd>These routines compute the irregular modified cylindrical Bessel function of zeroth order, K_0(x), for x &gt; 0.</dd> 
<dt>&quot;gsl_sf_bessel_K1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_K1($x)</dt> 
<dd>These routines compute the irregular modified cylindrical Bessel function of first order, K_1(x), for x &gt; 0.</dd> 
<dt>&quot;gsl_sf_bessel_Kn_e($n, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Kn($n, $x)&quot;</dt> 
<dd>These routines compute the irregular modified cylindrical Bessel function of order $n, K_n(x), for x &gt; 0.</dd> 
<dt>&quot;gsl_sf_bessel_Kn_array($nmin, $nmax, $x)&quot;</dt> 
<dd>This routine computes the values of the Irregular Modified Cylindrical Bessel Functions K_n($x) for n from $nmin to $nmax inclusive, returning the results in an array reference. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values. This function is only defined for positive $x and with throw an exception otherwise.</dd> 
<dt>&quot;gsl_sf_bessel_K0_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_K0_scaled($x)</dt> 
<dd>These routines compute the scaled irregular modified cylindrical Bessel function of zeroth order \exp(x) K_0(x) for x&gt;0.</dd> 
<dt>&quot;gsl_sf_bessel_K1_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_K1_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_Kn_scaled_e($n, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Kn_scaled($n, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Kn_scaled_array($nmin, $max, $x) &quot;</dt> 
<dd>This routine computes the values of the scaled irregular cylindrical Bessel functions exp(x) K_n(x) for n from nmin to nmax inclusive, storing the results in the array result_array. The start of the range nmin must be positive or zero. The domain of the function is x&gt;0. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_j0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_j0($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_j1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_j1($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_j2_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_j2($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_jl_e($l, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_jl($l, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_jl_array($lmax, $x)&quot;</dt> 
<dd>This routine computes the values of the regular spherical Bessel functions j_l(x) for l from 0 to $lmax inclusive for $lmax &gt;= 0 and $x &gt;= 0, returning the results in an array reference. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_jl_steed_array($lmax, $x)&quot;</dt> 
<dd>This routine uses Steed’s method to compute the values of the regular spherical Bessel functions j_l(x) for l from 0 to $lmax inclusive for $lmax &gt;= 0 and $x &gt;= 0, storing the results in the array result_array. The Steed/Barnett algorithm is described in Comp. Phys. Comm. 21, 297 (1981). Steed’s method is more stable than the recurrence used in the other functions but is also slower.</dd> 
<dt>&quot;gsl_sf_bessel_y0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_y0($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_y1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_y1($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_y2_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_y2($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_yl_e($l, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_yl($l, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_yl_array($lmax, $x)&quot;</dt> 
<dd>This routine computes the values of the irregular spherical Bessel functions y_l(x) for l from 0 to $lmax inclusive for lmax &gt;= 0, returning the results in an array reference. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_i0_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_i0_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_i1_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_i1_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_i2_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_i2_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_il_scaled_e($l, $x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_il_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_il_scaled_array($lmax, $x)&quot;</dt> 
<dd>This routine computes the values of the scaled regular modified spherical Bessel functions exp(-|x|) i_l(x) for l from 0 to $lmax inclusive for $lmax &gt;= 0, returning the results in an array reference. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_k0_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_k0_scale($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_k1_scaled_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_k1_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_k2_scaled_e($x, $result) &quot;</dt> 
 
<dt>gsl_sf_bessel_k2_scaled($x)</dt> 
 
<dt>&quot;gsl_sf_bessel_kl_scaled_e($l, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_kl_scaled($l, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_kl_scaled_array($lmax, $x)&quot;</dt> 
<dd>This routine computes the values of the scaled irregular modified spherical Bessel functions exp($x) k_l($x) for l from 0 to lmax inclusive for $lmax &gt;= 0 and $x&gt;0, returning the results in an array reference. The values are computed using recurrence relations for efficiency, and therefore may differ slightly from the exact values.</dd> 
<dt>&quot;gsl_sf_bessel_Jnu_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Jnu($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_sequence_Jnu_e &quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Ynu_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Ynu($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Inu_scaled_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Inu_scaled($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Inu_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Inu($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Knu_scaled_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Knu_scaled($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Knu_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_Knu($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_lnKnu_e($nu, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_lnKnu($nu, $x)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_zero_J0_e($s, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_zero_J0($s)</dt> 
 
<dt>&quot;gsl_sf_bessel_zero_J1_e($s, $result)&quot;</dt> 
 
<dt>gsl_sf_bessel_zero_J1($s)</dt> 
 
<dt>&quot;gsl_sf_bessel_zero_Jnu_e($nu, $s, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_bessel_zero_Jnu($nu, $s)&quot;</dt> 
 
<dt>&quot;gsl_sf_clausen_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_clausen($x)</dt> 
 
<dt>&quot;gsl_sf_hydrogenicR_1_e($Z, $r, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_hydrogenicR_1($Z, $r)&quot;</dt> 
 
<dt>&quot;gsl_sf_hydrogenicR_e($n, $l, $Z, $r, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_hydrogenicR($n, $l, $Z, $r)&quot;</dt> 
 
<dt>&quot;gsl_sf_coulomb_wave_FG_e($eta, $x, $L_F, $k, $F, gsl_sf_result * Fp, gsl_sf_result * G, $Gp)&quot; - This function computes the Coulomb wave functions F_L(\eta,x), G_{L-k}(\eta,x) and their derivatives F'_L(\eta,x), G'_{L-k}(\eta,x) with respect to $x. The parameters are restricted to L, L-k &gt; -1/2, x &gt; 0 and integer $k. Note that L itself is not restricted to being an integer. The results are stored in the parameters $F, $G for the function values and $Fp, $Gp for the derivative values. $F, $G, $Fp, $Gp are all gsl_result structs. If an overflow occurs, $GSL_EOVRFLW is returned and scaling exponents are returned as second and third values.</dt> 
 
<dt>&quot;gsl_sf_coulomb_wave_F_array &quot; -</dt> 
 
<dt>&quot;gsl_sf_coulomb_wave_FG_array&quot; -</dt> 
 
<dt>&quot;gsl_sf_coulomb_wave_FGp_array&quot; -</dt> 
 
<dt>&quot;gsl_sf_coulomb_wave_sphF_array&quot; -</dt> 
 
<dt>&quot;gsl_sf_coulomb_CL_e($L, $eta, $result)&quot; - This function computes the Coulomb wave function normalization constant C_L($eta) for $L &gt; -1.</dt> 
 
<dt>&quot;gsl_sf_coulomb_CL_arrayi&quot; -</dt> 
 
<dt>&quot;gsl_sf_coupling_3j_e($two_ja, $two_jb, $two_jc, $two_ma, $two_mb, $two_mc, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_coupling_3j($two_ja, $two_jb, $two_jc, $two_ma, $two_mb, $two_mc)&quot;</dt> 
<dd> <pre> These routines compute the Wigner 3-j coefficient,
   (ja jb jc
    ma mb mc)
 where the arguments are given in half-integer units, ja = $two_ja/2, ma = $two_ma/2, etc.
    </pre> </dd> 
<dt>&quot;gsl_sf_coupling_6j_e($two_ja, $two_jb, $two_jc, $two_jd, $two_je, $two_jf, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_coupling_6j($two_ja, $two_jb, $two_jc, $two_jd, $two_je, $two_jf)&quot;</dt> 
<dd> <pre> These routines compute the Wigner 6-j coefficient,
   {ja jb jc
    jd je jf}
 where the arguments are given in half-integer units, ja = $two_ja/2, ma = $two_ma/2, etc.
    </pre> </dd> 
<dt>&quot;gsl_sf_coupling_RacahW_e&quot;</dt> 
 
<dt>&quot;gsl_sf_coupling_RacahW&quot;</dt> 
 
<dt>&quot;gsl_sf_coupling_9j_e($two_ja, $two_jb, $two_jc, $two_jd, $two_je, $two_jf, $two_jg, $two_jh, $two_ji, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_coupling_9j($two_ja, $two_jb, $two_jc, $two_jd, $two_je, $two_jf, $two_jg, $two_jh, $two_ji)&quot;</dt> 
<dd>These routines compute the Wigner 9-j coefficient,  <pre>          {ja jb jc
           jd je jf
           jg jh ji}
 where the arguments are given in half-integer units, ja = two_ja/2, ma = two_ma/2, etc.
    </pre> </dd> 
<dt>&quot;gsl_sf_dawson_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_dawson($x)</dt> 
<dd>These routines compute the value of Dawson's integral for $x.</dd> 
<dt>&quot;gsl_sf_debye_1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_debye_1($x)</dt> 
<dd>These routines compute the first-order Debye function D_1(x) = (1/x) \int_0^x dt (t/(e^t - 1)).</dd> 
<dt>&quot;gsl_sf_debye_2_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_debye_2($x)</dt> 
<dd>These routines compute the second-order Debye function D_2(x) = (2/x^2) \int_0^x dt (t^2/(e^t - 1)).</dd> 
<dt>&quot;gsl_sf_debye_3_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_debye_3($x)</dt> 
<dd>These routines compute the third-order Debye function D_3(x) = (3/x^3) \int_0^x dt (t^3/(e^t - 1)).</dd> 
<dt>&quot;gsl_sf_debye_4_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_debye_4($x)</dt> 
<dd>These routines compute the fourth-order Debye function D_4(x) = (4/x^4) \int_0^x dt (t^4/(e^t - 1)).</dd> 
<dt>&quot;gsl_sf_debye_5_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_debye_5($x)</dt> 
<dd>These routines compute the fifth-order Debye function D_5(x) = (5/x^5) \int_0^x dt (t^5/(e^t - 1)).</dd> 
<dt>&quot;gsl_sf_debye_6_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_debye_6($x)</dt> 
<dd>These routines compute the sixth-order Debye function D_6(x) = (6/x^6) \int_0^x dt (t^6/(e^t - 1)).</dd> 
<dt>&quot;gsl_sf_dilog_e ($x, $result)&quot;</dt> 
 
<dt>gsl_sf_dilog($x)</dt> 
<dd> <pre> These routines compute the dilogarithm for a real argument. In Lewin's notation this is Li_2(x), the real part of the dilogarithm of a real x. It is defined by the integral representation Li_2(x) = - \Re \int_0^x ds \log(1-s) / s. Note that \Im(Li_2(x)) = 0 for x &lt;= 1, and -\pi\log(x) for x &gt; 1. Note that Abramowitz &amp; Stegun refer to the Spence integral S(x)=Li_2(1-x) as the dilogarithm rather than Li_2(x).
    </pre> </dd> 
<dt>&quot;gsl_sf_complex_dilog_xy_e&quot; -</dt> 
 
<dt>&quot;gsl_sf_complex_dilog_e($r, $theta, $result_re, $result_im)&quot; - This function computes the full complex-valued dilogarithm for the complex argument z = r \exp(i \theta). The real and imaginary parts of the result are returned in the $result_re and $result_im gsl_result structs.</dt> 
 
<dt>&quot;gsl_sf_complex_spence_xy_e&quot; -</dt> 
 
<dt>&quot;gsl_sf_multiply&quot;</dt> 
 
<dt>&quot;gsl_sf_multiply_e($x, $y, $result)&quot; - This function multiplies $x and $y storing the product and its associated error in $result.</dt> 
 
<dt>&quot;gsl_sf_multiply_err_e($x, $dx, $y, $dy, $result)&quot; - This function multiplies $x and $y with associated absolute errors $dx and $dy. The product xy +/- xy \sqrt((dx/x)^2 +(dy/y)^2) is stored in $result.</dt> 
 
<dt>&quot;gsl_sf_ellint_Kcomp_e($k, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_Kcomp($k, $mode)&quot;</dt> 
<dd>These routines compute the complete elliptic integral K($k) to the accuracy specified by the mode variable mode. Note that Abramowitz &amp; Stegun define this function in terms of the parameter m = k^2.</dd> 
<dt>&quot;gsl_sf_ellint_Ecomp_e($k, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_Ecomp($k, $mode)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_Pcomp_e($k, $n, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_Pcomp($k, $n, $mode)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_Dcomp_e&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_Dcomp &quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_F_e($phi, $k, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_F($phi, $k, $mode)&quot;</dt> 
<dd>These routines compute the incomplete elliptic integral F($phi,$k) to the accuracy specified by the mode variable mode. Note that Abramowitz &amp; Stegun define this function in terms of the parameter m = k^2.</dd> 
<dt>&quot;gsl_sf_ellint_E_e($phi, $k, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_E($phi, $k, $mode)&quot;</dt> 
<dd>These routines compute the incomplete elliptic integral E($phi,$k) to the accuracy specified by the mode variable mode. Note that Abramowitz &amp; Stegun define this function in terms of the parameter m = k^2.</dd> 
<dt>&quot;gsl_sf_ellint_P_e($phi, $k, $n, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_P($phi, $k, $n, $mode)&quot;</dt> 
<dd>These routines compute the incomplete elliptic integral \Pi(\phi,k,n) to the accuracy specified by the mode variable mode. Note that Abramowitz &amp; Stegun define this function in terms of the parameters m = k^2 and \sin^2(\alpha) = k^2, with the change of sign n \to -n.</dd> 
<dt>&quot;gsl_sf_ellint_D_e($phi, $k, $n, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_D($phi, $k, $n, $mode)&quot;</dt> 
<dd>These functions compute the incomplete elliptic integral D(\phi,k) which is defined through the Carlson form RD(x,y,z) by the following relation, D(\phi,k,n) = (1/3)(\sin(\phi))^3 RD (1-\sin^2(\phi), 1-k^2 \sin^2(\phi), 1). The argument $n is not used and will be removed in a future release.</dd> 
<dt>&quot;gsl_sf_ellint_RC_e($x, $y, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_RC($x, $y, $mode)&quot;</dt> 
<dd> <pre> These routines compute the incomplete elliptic integral RC($x,$y) to the accuracy specified by the mode variable $mode.
    </pre> </dd> 
<dt>&quot;gsl_sf_ellint_RD_e($x, $y, $z, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_RD($x, $y, $z, $mode)&quot;</dt> 
<dd> <pre> These routines compute the incomplete elliptic integral RD($x,$y,$z) to the accuracy specified by the mode variable $mode.
    </pre> </dd> 
<dt>&quot;gsl_sf_ellint_RF_e($x, $y, $z, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_RF($x, $y, $z, $mode)&quot;</dt> 
<dd> <pre> These routines compute the incomplete elliptic integral RF($x,$y,$z) to the accuracy specified by the mode variable $mode.
    </pre> </dd> 
<dt>&quot;gsl_sf_ellint_RJ_e($x, $y, $z, $p, $mode, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_ellint_RJ($x, $y, $z, $p, $mode)&quot;</dt> 
<dd> <pre> These routines compute the incomplete elliptic integral RJ($x,$y,$z,$p) to the accuracy specified by the mode variable $mode.
    </pre> </dd> 
<dt>&quot;gsl_sf_elljac_e($u, $m)&quot; - This function computes the Jacobian elliptic functions sn(u|m), cn(u|m), dn(u|m) by descending Landen transformations. The function returns 0 if the operation succeeded, 1 otherwise and then returns the result of sn, cn and dn in this order.</dt> 
 
<dt>&quot;gsl_sf_erfc_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_erfc($x)</dt> 
<dd>These routines compute the complementary error function erfc(x) = 1 - erf(x) = (2/\sqrt(\pi)) \int_x^\infty \exp(-t^2).</dd> 
<dt>&quot;gsl_sf_log_erfc_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_log_erfc($x)</dt> 
<dd>These routines compute the logarithm of the complementary error function \log(\erfc(x)).</dd> 
<dt>&quot;gsl_sf_erf_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_erf($x)</dt> 
<dd>These routines compute the error function erf(x), where erf(x) = (2/\sqrt(\pi)) \int_0^x dt \exp(-t^2).</dd> 
<dt>&quot;gsl_sf_erf_Z_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_erf_Z($x)</dt> 
<dd>These routines compute the Gaussian probability density function Z(x) = (1/\sqrt{2\pi}) \exp(-x^2/2).</dd> 
<dt>&quot;gsl_sf_erf_Q_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_erf_Q($x)</dt> 
<dd> <pre> These routines compute the upper tail of the Gaussian probability function Q(x) = (1/\sqrt{2\pi}) \int_x^\infty dt \exp(-t^2/2). The hazard function for the normal distribution, also known as the inverse Mill's ratio, is defined as, h(x) = Z(x)/Q(x) = \sqrt{2/\pi} \exp(-x^2 / 2) / \erfc(x/\sqrt 2) It decreases rapidly as x approaches -\infty and asymptotes to h(x) \sim x as x approaches +\infty.
    </pre> </dd> 
<dt>&quot;gsl_sf_hazard_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_hazard($x)</dt> 
<dd> <pre> These routines compute the hazard function for the normal distribution.
    </pre> </dd> 
<dt>&quot;gsl_sf_exp_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_exp($x)</dt> 
<dd> <pre> These routines provide an exponential function \exp(x) using GSL semantics and error checking.
    </pre> </dd> 
<dt>&quot;gsl_sf_exp_e10_e&quot; -</dt> 
 
<dt>&quot;gsl_sf_exp_mult_e &quot;</dt> 
 
<dt>&quot;gsl_sf_exp_mult&quot;</dt> 
 
<dt>&quot;gsl_sf_exp_mult_e10_e&quot; -</dt> 
 
<dt>&quot;gsl_sf_expm1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_expm1($x)</dt> 
<dd>These routines compute the quantity \exp(x)-1 using an algorithm that is accurate for small x.</dd> 
<dt>&quot;gsl_sf_exprel_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_exprel($x)</dt> 
<dd>These routines compute the quantity (\exp(x)-1)/x using an algorithm that is accurate for small x. For small x the algorithm is based on the expansion (\exp(x)-1)/x = 1 + x/2 + x^2/(2*3) + x^3/(2*3*4) + \dots.</dd> 
<dt>&quot;gsl_sf_exprel_2_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_exprel_2($x)</dt> 
<dd>These routines compute the quantity 2(\exp(x)-1-x)/x^2 using an algorithm that is accurate for small x. For small x the algorithm is based on the expansion 2(\exp(x)-1-x)/x^2 = 1 + x/3 + x^2/(3*4) + x^3/(3*4*5) + \dots.</dd> 
<dt>&quot;gsl_sf_exprel_n_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_exprel_n($x)</dt> 
<dd>These routines compute the N-relative exponential, which is the n-th generalization of the functions gsl_sf_exprel and gsl_sf_exprel2. The N-relative exponential is given by, <br/> exprel_N(x) = N!/x^N (\exp(x) - \sum_{k=0}^{N-1} x^k/k!) <br/> = 1 + x/(N+1) + x^2/((N+1)(N+2)) + ... <br/> = 1F1 (1,1+N,x)</dd> 
<dt>&quot;gsl_sf_exp_err_e($x, $dx, $result)&quot; - This function exponentiates $x with an associated absolute error $dx.</dt> 
 
<dt>&quot;gsl_sf_exp_err_e10_e&quot; -</dt> 
 
<dt>&quot;gsl_sf_exp_mult_err_e($x, $dx, $y, $dy, $result)&quot; -</dt> 
 
<dt>&quot;gsl_sf_exp_mult_err_e10_e&quot; -</dt> 
 
<dt>&quot;gsl_sf_expint_E1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_expint_E1($x)</dt> 
<dd>These routines compute the exponential integral E_1(x), E_1(x) := \Re \int_1^\infty dt \exp(-xt)/t.</dd> 
<dt>&quot;gsl_sf_expint_E2_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_expint_E2($x)</dt> 
<dd>These routines compute the second-order exponential integral E_2(x), <br/> E_2(x) := \Re \int_1^\infty dt \exp(-xt)/t^2.</dd> 
<dt>&quot;gsl_sf_expint_En_e($n, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_expint_En($n, $x)&quot;</dt> 
<dd>These routines compute the exponential integral E_n(x) of order n, <br/> E_n(x) := \Re \int_1^\infty dt \exp(-xt)/t^n.</dd> 
<dt>&quot;gsl_sf_expint_E1_scaled_e &quot;</dt> 
 
<dt>&quot;gsl_sf_expint_E1_scaled&quot;</dt> 
 
<dt>&quot;gsl_sf_expint_E2_scaled_e&quot;</dt> 
 
<dt>&quot;gsl_sf_expint_E2_scaled &quot;</dt> 
 
<dt>&quot;gsl_sf_expint_En_scaled_e&quot;</dt> 
 
<dt>&quot;gsl_sf_expint_En_scaled&quot;</dt> 
 
<dt>&quot;gsl_sf_expint_Ei_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_expint_Ei($x)</dt> 
<dd>These routines compute the exponential integral Ei(x), Ei(x) := - PV(\int_{-x}^\infty dt \exp(-t)/t) where PV denotes the principal value of the integral.</dd> 
<dt>&quot;gsl_sf_expint_Ei_scaled_e&quot;</dt> 
 
<dt>&quot;gsl_sf_expint_Ei_scaled &quot;</dt> 
 
<dt>&quot;gsl_sf_Shi_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_Shi($x)</dt> 
<dd>These routines compute the integral Shi(x) = \int_0^x dt \sinh(t)/t.</dd> 
<dt>&quot;gsl_sf_Chi_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_Chi($x)</dt> 
<dd>These routines compute the integral Chi(x) := \Re[ \gamma_E + \log(x) + \int_0^x dt (\cosh[t]-1)/t] , where \gamma_E is the Euler constant (available as $M_EULER from the Math::GSL::Const module).</dd> 
<dt>&quot;gsl_sf_expint_3_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_expint_3($x)</dt> 
<dd>These routines compute the third-order exponential integral Ei_3(x) = \int_0^xdt \exp(-t^3) for x &gt;= 0.</dd> 
<dt>&quot;gsl_sf_Si_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_Si($x)</dt> 
<dd>These routines compute the Sine integral Si(x) = \int_0^x dt \sin(t)/t.</dd> 
<dt>&quot;gsl_sf_Ci_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_Ci($x)</dt> 
<dd>These routines compute the Cosine integral Ci(x) = -\int_x^\infty dt \cos(t)/t for x &gt; 0.</dd> 
<dt>&quot;gsl_sf_fermi_dirac_m1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_m1($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral with an index of -1. This integral is given by F_{-1}(x) = e^x / (1 + e^x).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_0($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral with an index of 0. This integral is given by F_0(x) = \ln(1 + e^x).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_1($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral with an index of 1, F_1(x) = \int_0^\infty dt (t /(\exp(t-x)+1)).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_2_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_2($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral with an index of 2, F_2(x) = (1/2) \int_0^\infty dt (t^2 /(\exp(t-x)+1)).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_int_e($j, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_fermi_dirac_int($j, $x)&quot;</dt> 
<dd>These routines compute the complete Fermi-Dirac integral with an integer index of j, F_j(x) = (1/\Gamma(j+1)) \int_0^\infty dt (t^j /(\exp(t-x)+1)).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_mhalf_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_mhalf($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral F_{-1/2}(x).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_half_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_half($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral F_{1/2}(x).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_3half_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_fermi_dirac_3half($x)</dt> 
<dd>These routines compute the complete Fermi-Dirac integral F_{3/2}(x).</dd> 
<dt>&quot;gsl_sf_fermi_dirac_inc_0_e($x, $b, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_fermi_dirac_inc_0($x, $b, $result)&quot;</dt> 
<dd>These routines compute the incomplete Fermi-Dirac integral with an index of zero, F_0(x,b) = \ln(1 + e^{b-x}) - (b-x).</dd> 
<dt>&quot;gsl_sf_legendre_Pl_e($l, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_Pl($l, $x)&quot;</dt> 
<dd>These functions evaluate the Legendre polynomial P_l(x) for a specific value of l, x subject to l &gt;= 0, |x| &lt;= 1</dd> 
<dt>&quot;gsl_sf_legendre_Pl_array&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_Pl_deriv_array&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_P1_e($x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_P2_e($x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_P3_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_legendre_P1($x)</dt> 
 
<dt>gsl_sf_legendre_P2($x)</dt> 
 
<dt>gsl_sf_legendre_P3($x)</dt> 
<dd>These functions evaluate the Legendre polynomials P_l(x) using explicit representations for l=1, 2, 3.</dd> 
<dt>&quot;gsl_sf_legendre_Q0_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_legendre_Q0($x)</dt> 
<dd>These routines compute the Legendre function Q_0(x) for x &gt; -1, x != 1.</dd> 
<dt>&quot;gsl_sf_legendre_Q1_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_legendre_Q1($x)</dt> 
<dd>These routines compute the Legendre function Q_1(x) for x &gt; -1, x != 1.</dd> 
<dt>&quot;gsl_sf_legendre_Ql_e($l, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_Ql($l, $x)&quot;</dt> 
<dd>These routines compute the Legendre function Q_l(x) for x &gt; -1, x != 1 and l &gt;= 0.</dd> 
<dt>&quot;gsl_sf_legendre_Plm_e($l, $m, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_Plm($l, $m, $x)&quot;</dt> 
<dd>These routines compute the associated Legendre polynomial P_l^m(x) for m &gt;= 0, l &gt;= m, |x| &lt;= 1.</dd> 
<dt>&quot;gsl_sf_legendre_Plm_array&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_Plm_deriv_array &quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_sphPlm_e($l, $m, $x, $result)&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_sphPlm($l, $m, $x)&quot;</dt> 
<dd>These routines compute the normalized associated Legendre polynomial $\sqrt{(2l+1)/(4\pi)} \sqrt{(l-m)!/(l+m)!} P_l^m(x)$ suitable for use in spherical harmonics. The parameters must satisfy m &gt;= 0, l &gt;= m, |x| &lt;= 1. Theses routines avoid the overflows that occur for the standard normalization of P_l^m(x).</dd> 
<dt>&quot;gsl_sf_legendre_sphPlm_array &quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_sphPlm_deriv_array&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_array_size&quot; -</dt> 
 
<dt>&quot;gsl_sf_lngamma_e($x, $result)&quot;</dt> 
 
<dt>gsl_sf_lngamma($x)</dt> 
<dd>These routines compute the logarithm of the Gamma function, \log(\Gamma(x)), subject to x not being a negative integer or zero. For x&lt;0 the real part of \log(\Gamma(x)) is returned, which is equivalent to \log(|\Gamma(x)|). The function is computed using the real Lanczos method.</dd> 
<dt>&quot;gsl_sf_lngamma_sgn_e($x, $result_lg)&quot; - This routine returns the sign of the gamma function and the logarithm of its magnitude into this order, subject to $x not being a negative integer or zero. The function is computed using the real Lanczos method. The value of the gamma function can be reconstructed using the relation \Gamma(x) = sgn * \exp(resultlg).</dt> 
 
<dt>&quot;gsl_sf_gamma_e &quot;</dt> 
 
<dt>&quot;gsl_sf_gamma&quot;</dt> 
 
<dt>&quot;gsl_sf_gammastar_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gammastar &quot;</dt> 
 
<dt>&quot;gsl_sf_gammainv_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gammainv&quot;</dt> 
 
<dt>&quot;gsl_sf_lngamma_complex_e &quot;</dt> 
 
<dt>&quot;gsl_sf_gamma_inc_Q_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gamma_inc_Q&quot;</dt> 
 
<dt>&quot;gsl_sf_gamma_inc_P_e &quot;</dt> 
 
<dt>&quot;gsl_sf_gamma_inc_P&quot;</dt> 
 
<dt>&quot;gsl_sf_gamma_inc_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gamma_inc &quot;</dt> 
 
<dt>&quot;gsl_sf_taylorcoeff_e&quot;</dt> 
 
<dt>&quot;gsl_sf_taylorcoeff&quot;</dt> 
 
<dt>&quot;gsl_sf_fact_e &quot;</dt> 
 
<dt>&quot;gsl_sf_fact&quot;</dt> 
 
<dt>&quot;gsl_sf_doublefact_e&quot;</dt> 
 
<dt>&quot;gsl_sf_doublefact &quot;</dt> 
 
<dt>&quot;gsl_sf_lnfact_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lnfact&quot;</dt> 
 
<dt>&quot;gsl_sf_lndoublefact_e &quot;</dt> 
 
<dt>&quot;gsl_sf_lndoublefact&quot;</dt> 
 
<dt>&quot;gsl_sf_lnchoose_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lnchoose &quot;</dt> 
 
<dt>&quot;gsl_sf_choose_e&quot;</dt> 
 
<dt>&quot;gsl_sf_choose&quot;</dt> 
 
<dt>&quot;gsl_sf_lnpoch_e &quot;</dt> 
 
<dt>&quot;gsl_sf_lnpoch&quot;</dt> 
 
<dt>&quot;gsl_sf_lnpoch_sgn_e&quot;</dt> 
 
<dt>&quot;gsl_sf_poch_e &quot;</dt> 
 
<dt>&quot;gsl_sf_poch&quot;</dt> 
 
<dt>&quot;gsl_sf_pochrel_e&quot;</dt> 
 
<dt>&quot;gsl_sf_pochrel &quot;</dt> 
 
<dt>&quot;gsl_sf_lnbeta_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lnbeta&quot;</dt> 
 
<dt>&quot;gsl_sf_lnbeta_sgn_e &quot;</dt> 
 
<dt>&quot;gsl_sf_beta_e&quot;</dt> 
 
<dt>&quot;gsl_sf_beta&quot;</dt> 
 
<dt>&quot;gsl_sf_beta_inc_e &quot;</dt> 
 
<dt>&quot;gsl_sf_beta_inc&quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_1_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_2_e &quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_3_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_1&quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_2 &quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_3&quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_n_e&quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_n &quot;</dt> 
 
<dt>&quot;gsl_sf_gegenpoly_array&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_0F1_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_0F1 &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_1F1_int_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_1F1_int&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_1F1_e &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_1F1&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_U_int_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_U_int &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_U_int_e10_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_U_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_U &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_U_e10_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1 &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_conj_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_conj&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_renorm_e &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_renorm&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_conj_renorm_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F1_conj_renorm &quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F0_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hyperg_2F0&quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_1_e &quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_2_e&quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_3_e&quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_1 &quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_2&quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_3&quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_n_e &quot;</dt> 
 
<dt>&quot;gsl_sf_laguerre_n&quot;</dt> 
 
<dt>&quot;gsl_sf_lambert_W0_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lambert_W0 &quot;</dt> 
 
<dt>&quot;gsl_sf_lambert_Wm1_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lambert_Wm1&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_half_e &quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_half&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_mhalf_e&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_mhalf &quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_0_e&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_0&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_1_e &quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_1&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_sph_reg_e&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_sph_reg &quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_cyl_reg_e&quot;</dt> 
 
<dt>&quot;gsl_sf_conicalP_cyl_reg&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d_0_e &quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d_0&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d_1_e&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d_1 &quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d_e&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d&quot;</dt> 
 
<dt>&quot;gsl_sf_legendre_H3d_array &quot;</dt> 
 
<dt>&quot;gsl_sf_log_e&quot;</dt> 
 
<dt>&quot;gsl_sf_log&quot;</dt> 
 
<dt>&quot;gsl_sf_log_abs_e &quot;</dt> 
 
<dt>&quot;gsl_sf_log_abs&quot;</dt> 
 
<dt>&quot;gsl_sf_complex_log_e&quot;</dt> 
 
<dt>&quot;gsl_sf_log_1plusx_e &quot;</dt> 
 
<dt>&quot;gsl_sf_log_1plusx&quot;</dt> 
 
<dt>&quot;gsl_sf_log_1plusx_mx_e&quot;</dt> 
 
<dt>&quot;gsl_sf_log_1plusx_mx &quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_a_array&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_b_array&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_a &quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_b&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_a_coeff&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_b_coeff &quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_alloc&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_free&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_ce &quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_se&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_ce_array&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_se_array &quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_Mc&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_Ms&quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_Mc_array &quot;</dt> 
 
<dt>&quot;gsl_sf_mathieu_Ms_array&quot;</dt> 
 
<dt>&quot;gsl_sf_pow_int_e&quot;</dt> 
 
<dt>&quot;gsl_sf_pow_int &quot;</dt> 
 
<dt>&quot;gsl_sf_psi_int_e&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_int&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_e &quot;</dt> 
 
<dt>&quot;gsl_sf_psi&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_1piy_e&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_1piy &quot;</dt> 
 
<dt>&quot;gsl_sf_complex_psi_e&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_1_int_e&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_1_int &quot;</dt> 
 
<dt>&quot;gsl_sf_psi_1_e &quot;</dt> 
 
<dt>&quot;gsl_sf_psi_1&quot;</dt> 
 
<dt>&quot;gsl_sf_psi_n_e &quot;</dt> 
 
<dt>&quot;gsl_sf_psi_n&quot;</dt> 
 
<dt>&quot;gsl_sf_result_smash_e&quot;</dt> 
 
<dt>&quot;gsl_sf_synchrotron_1_e &quot;</dt> 
 
<dt>&quot;gsl_sf_synchrotron_1&quot;</dt> 
 
<dt>&quot;gsl_sf_synchrotron_2_e&quot;</dt> 
 
<dt>&quot;gsl_sf_synchrotron_2 &quot;</dt> 
 
<dt>&quot;gsl_sf_transport_2_e&quot;</dt> 
 
<dt>&quot;gsl_sf_transport_2&quot;</dt> 
 
<dt>&quot;gsl_sf_transport_3_e &quot;</dt> 
 
<dt>&quot;gsl_sf_transport_3&quot;</dt> 
 
<dt>&quot;gsl_sf_transport_4_e&quot;</dt> 
 
<dt>&quot;gsl_sf_transport_4 &quot;</dt> 
 
<dt>&quot;gsl_sf_transport_5_e&quot;</dt> 
 
<dt>&quot;gsl_sf_transport_5&quot;</dt> 
 
<dt>&quot;gsl_sf_sin_e &quot;</dt> 
 
<dt>&quot;gsl_sf_sin&quot;</dt> 
 
<dt>&quot;gsl_sf_cos_e&quot;</dt> 
 
<dt>&quot;gsl_sf_cos &quot;</dt> 
 
<dt>&quot;gsl_sf_hypot_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hypot&quot;</dt> 
 
<dt>&quot;gsl_sf_complex_sin_e &quot;</dt> 
 
<dt>&quot;gsl_sf_complex_cos_e&quot;</dt> 
 
<dt>&quot;gsl_sf_complex_logsin_e&quot;</dt> 
 
<dt>&quot;gsl_sf_sinc_e &quot;</dt> 
 
<dt>&quot;gsl_sf_sinc&quot;</dt> 
 
<dt>&quot;gsl_sf_lnsinh_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lnsinh &quot;</dt> 
 
<dt>&quot;gsl_sf_lncosh_e&quot;</dt> 
 
<dt>&quot;gsl_sf_lncosh&quot;</dt> 
 
<dt>&quot;gsl_sf_polar_to_rect &quot;</dt> 
 
<dt>&quot;gsl_sf_rect_to_polar&quot;</dt> 
 
<dt>&quot;gsl_sf_sin_err_e&quot;</dt> 
 
<dt>&quot;gsl_sf_cos_err_e &quot;</dt> 
 
<dt>&quot;gsl_sf_angle_restrict_symm_e&quot;</dt> 
 
<dt>&quot;gsl_sf_angle_restrict_symm&quot;</dt> 
 
<dt>&quot;gsl_sf_angle_restrict_pos_e &quot;</dt> 
 
<dt>&quot;gsl_sf_angle_restrict_pos&quot;</dt> 
 
<dt>&quot;gsl_sf_angle_restrict_symm_err_e&quot;</dt> 
 
<dt>&quot;gsl_sf_angle_restrict_pos_err_e &quot;</dt> 

</dl> <dl> 
<dt>&quot;gsl_sf_atanint_e&quot;</dt> 
 
<dt>&quot;gsl_sf_atanint&quot;</dt> 
<dd>These routines compute the Arctangent integral, which is defined as AtanInt(x) = \int_0^x dt \arctan(t)/t.</dd>
</dl> 
<dl> 
<dt>&quot;gsl_sf_zeta_int_e &quot;</dt> 
 
<dt>&quot;gsl_sf_zeta_int&quot;</dt> 
 
<dt>&quot;gsl_sf_zeta_e gsl_sf_zeta &quot;</dt> 
 
<dt>&quot;gsl_sf_zetam1_e&quot;</dt> 
 
<dt>&quot;gsl_sf_zetam1&quot;</dt> 
 
<dt>&quot;gsl_sf_zetam1_int_e &quot;</dt> 
 
<dt>&quot;gsl_sf_zetam1_int&quot;</dt> 
 
<dt>&quot;gsl_sf_hzeta_e&quot;</dt> 
 
<dt>&quot;gsl_sf_hzeta &quot;</dt> 
 
<dt>&quot;gsl_sf_eta_int_e&quot;</dt> 
 
<dt>&quot;gsl_sf_eta_int&quot;</dt> 
 
<dt>&quot;gsl_sf_eta_e&quot;</dt> 
 
<dt>&quot;gsl_sf_eta &quot;</dt> 

</dl>
<p>This module also contains the following constants used as mode in various of those functions :</p>
<ul> <li>GSL_PREC_DOUBLE - Double-precision, a relative accuracy of approximately 2 * 10^-16.</li> <li>GSL_PREC_SINGLE - Single-precision, a relative accuracy of approximately 10^-7.</li> <li>GSL_PREC_APPROX - Approximate values, a relative accuracy of approximately 5 * 10^-4.</li>
</ul>

<pre> You can import the functions that you want to use by giving a space separated
 list to Math::GSL::SF when you use the package.  You can also write
 use Math::GSL::SF qw/:all/
 to use all available functions of the module. Note that
 the tag names begin with a colon.  Other tags are also available, here is a
 complete list of all tags for this module :
</pre>
<dl> 
<dt>&quot;airy&quot;</dt> 
 
<dt>&quot;bessel&quot;</dt> 
 
<dt>&quot;clausen&quot;</dt> 
 
<dt>&quot;hydrogenic&quot;</dt> 
 
<dt>&quot;coulumb&quot;</dt> 
 
<dt>&quot;coupling&quot;</dt> 
 
<dt>&quot;dawson&quot;</dt> 
 
<dt>&quot;debye&quot;</dt> 
 
<dt>&quot;dilog&quot;</dt> 
 
<dt>&quot;factorial&quot;</dt> 
 
<dt>&quot;misc&quot;</dt> 
 
<dt>&quot;elliptic&quot;</dt> 
 
<dt>&quot;error&quot;</dt> 
 
<dt>&quot;hypergeometric&quot;</dt> 
 
<dt>&quot;laguerre&quot;</dt> 
 
<dt>&quot;legendre&quot;</dt> 
 
<dt>&quot;gamma&quot;</dt> 
 
<dt>&quot;transport&quot;</dt> 
 
<dt>&quot;trig&quot;</dt> 
 
<dt>&quot;zeta&quot;</dt> 
 
<dt>&quot;eta&quot;</dt> 
 
<dt>&quot;vars&quot;</dt> 

</dl>
<p>For more information on the functions, we refer you to the GSL official documentation: &lt;http://www.gnu.org/software/gsl/manual/html_node/&gt;</p> <h2>EXAMPLES</h2>
<p>This example computes the dilogarithm of 1/10 :</p>

<pre>    use Math::GSL::SF qw/dilog/;
    my $x = gsl_sf_dilog(0.1);
    print &quot;gsl_sf_dilog(0.1) = $x\n&quot;;
</pre>
<p>An example using Math::GSL::SF and gnuplot is in the <b>examples/sf</b> folder of the source code.</p> <h2>AUTHORS</h2>
<p>Jonathan &quot;Duke&quot; Leto &lt;jonathan@leto.net&gt; and Thierry Moisan &lt;thierry.moisan@gmail.com&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2008-2024 Jonathan &quot;Duke&quot; Leto and Thierry Moisan</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
