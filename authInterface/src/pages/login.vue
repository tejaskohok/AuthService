<template>
    <div >
        <form :style="{'display': 'grid', 'gap':'10px', 'margin-top': '120px'}">
            <label> Username : <input type="text"  name="username"></input> </label>
            <label> Password : <input type="password" name="password"></input></label>
            <label for="login-type">Choose login type:</label>
            <select name="loginType" id="login-type">
                <option value="">--Login Type--</option>
                <option value="Session">Session</option>
                <option value="JWT">JWT</option>
                <option value="OCID">Open Connect</option>
            </select>
            <button>Login</button>
        </form>

        <a href=""><h4>Click Here!</h4></a>
    </div>

</template>

<script>
    import { defineComponent } from "vue";
    const login = defineComponent({
        name: "Login",

    })

    export default login;
</script>