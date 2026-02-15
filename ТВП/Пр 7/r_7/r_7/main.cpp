#include <iostream>
#include <string>
#include <openssl/md5.h>
#include <openssl/rand.h>
#include <iomanip>
#include <sstream>

std::string generate_salt(size_t length) {
    unsigned char salt[length];
    if (!RAND_bytes(salt, sizeof(salt))) {
        throw std::runtime_error("Не удалось сгенерировать соль");
    }
    
    std::ostringstream oss;
    for (size_t i = 0; i < length; ++i) {
        oss << std::hex << std::setw(2) << std::setfill('0') << (int)salt[i];
    }
    return oss.str();
}

std::string hash_password(const std::string& password, const std::string& salt) {
    std::string salted_password = password + salt;
    unsigned char digest[MD5_DIGEST_LENGTH];
    MD5(reinterpret_cast<const unsigned char*>(salted_password.c_str()), salted_password.size(), digest);
    
    std::ostringstream oss;
    for (int i = 0; i < MD5_DIGEST_LENGTH; ++i) {
        oss << std::hex << std::setw(2) << std::setfill('0') << (int)digest[i];
    }
    return oss.str();
}

int main() {
    std::string password;
    std::cout << "Введите пароль: ";
    std::getline(std::cin, password);

    // Генерация уникальной соли
    std::string salt = generate_salt(16);
    std::cout << "Соль: " << salt << std::endl;

    // Хеширование пароля с солью
    std::string hashed_password = hash_password(password, salt);
    std::cout << "Хешированный пароль: " << hashed_password << std::endl;

    return 0;
}