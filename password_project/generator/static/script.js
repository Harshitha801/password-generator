const characters = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!#$%&'()*+,-./:;<=>?@[\\]^_`{|}~";

function generatePassword() {
  let length = parseInt(document.getElementById("length").value);
  let repeat = document.getElementById("repeat").value;
  let password = "";

  if (isNaN(length) || length <= 0) {
    alert("Please enter a valid password length.");
    return;
  }

  if (repeat === "1") { 
    if (length > characters.length) {
      alert("Length too long without repetition!");
      return;
    }
    let chars = characters.split("");
    for (let i = 0; i < length; i++) {
      let idx = Math.floor(Math.random() * chars.length);
      password += chars[idx];
      chars.splice(idx, 1);
    }
  } else {
    for (let i = 0; i < length; i++) {
      password += characters.charAt(Math.floor(Math.random() * characters.length));
    }
  }

  document.getElementById("output").innerText = password;
}

function copyPassword() {
  const password = document.getElementById("output").innerText;
  if (!password) {
    alert("No password generated!");
    return;
  }
  navigator.clipboard.writeText(password).then(() => {
    alert("Password copied to clipboard ✅");
  });
}
